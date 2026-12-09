import os
import gc
import random

import numpy as np
import pysubs2
import soundfile as sf
import torch
from pydub import AudioSegment
import gradio as gr

from app.abus_genuine import *
from app.abus_path import *
from app.abus_ffmpeg import *
from app.abus_text import *
from app.abus_nlp_spacy import *
from app.abus_audio import *

import structlog
logger = structlog.get_logger()


os.environ['HF_HUB_DISABLE_SYMLINKS_WARNING'] = 'True'

# VoxCPM2 (OpenBMB, Apache-2.0): 2B, 30개 언어(한국어 포함), 48kHz 출력.
# 가중치(~4.6GB)는 최초 사용 시 공식 HF 리포에서 model/voxcpm/VoxCPM2 로 받는다.
VOXCPM_HF_REPO = "openbmb/VoxCPM2"
VOXCPM_MODEL_NAME = "VoxCPM2"

# Inference modes
VOXCPM_MODE_CLONE = "Clone"                 # reference audio only (+ optional style)
VOXCPM_MODE_ULTIMATE = "Clone + Transcript" # reference audio + its exact transcript: closest to the reference voice
VOXCPM_MODE_DESIGN = "Voice Design"         # no reference audio: the voice comes from the style description
VOXCPM_MODE_CHOICES = [VOXCPM_MODE_CLONE, VOXCPM_MODE_ULTIMATE, VOXCPM_MODE_DESIGN]


class VoxCPMInference:
    # 음성합성 탭과 더빙 스튜디오가 같은 2B 모델을 공유한다 (인스턴스마다 로드하면 VRAM이 두 배로 든다).
    _shared_model = None

    def __init__(self):
        pass


    def _model_dir(self):
        return os.path.join(path_model_folder(), "voxcpm", VOXCPM_MODEL_NAME)


    def _create_model(self):
        model_dir = self._model_dir()
        if not os.path.exists(os.path.join(model_dir, "config.json")):
            logger.info(f"[abus_tts_voxcpm.py] downloading {VOXCPM_HF_REPO} to {model_dir} ...")
            from huggingface_hub import snapshot_download
            snapshot_download(repo_id=VOXCPM_HF_REPO, local_dir=model_dir)

        from voxcpm import VoxCPM
        print("Creating VoxCPM2...")
        # load_denoiser=False: the optional ZipEnhancer denoiser is fetched from ModelScope (China),
        #   which is slow or unreachable on many networks; reference audio is trimmed by us instead.
        # optimize=False: torch.compile needs triton (absent on Windows) and adds a long warm-up.
        return VoxCPM.from_pretrained(model_dir, load_denoiser=False, optimize=False)


    @property
    def model(self):
        if VoxCPMInference._shared_model is None:
            VoxCPMInference._shared_model = self._create_model()
        return VoxCPMInference._shared_model


    @staticmethod
    def release_cuda_memory():
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
            logger.debug(f'[abus_tts_voxcpm.py] release_cuda_memory - OK!! ')


    @staticmethod
    def set_random_seed():
        seed = random.randint(1, 100000000)
        random.seed(seed)
        np.random.seed(seed)
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)


    @staticmethod
    def _styled_text(text: str, style: str):
        style = (style or "").strip().strip("()").strip()
        return f"({style}){text}" if style else text


    def generate_audio(self, dubbing_text: str, output_file: str, ref_audio, ref_text, inference_mode, style, cfg_value, inference_timesteps):
        logger.debug(f"[abus_tts_voxcpm.py] generate_audio - mode = {inference_mode}, ref_audio = {ref_audio}, style = {style}, dubbing_text = {dubbing_text}")

        kwargs = dict(text=self._styled_text(dubbing_text, style), cfg_value=float(cfg_value), inference_timesteps=int(inference_timesteps))
        if inference_mode != VOXCPM_MODE_DESIGN:
            kwargs["reference_wav_path"] = ref_audio
            if inference_mode == VOXCPM_MODE_ULTIMATE:
                # the official recipe for maximum similarity: same clip as reference and as prompt
                kwargs["prompt_wav_path"] = ref_audio
                kwargs["prompt_text"] = ref_text

        wav = self.model.generate(**kwargs)
        sf.write(output_file, wav, self.model.tts_model.sample_rate)


    def request_tts(self, line: str, output_file: str, ref_audio, ref_text, inference_mode, style, cfg_value, inference_timesteps, audio_format):
        line = AbusText.normalize_text(line)
        if len(line) < 1:
            logger.warning(f"[abus_tts_voxcpm.py] request_tts - error: no line")
            return False

        logger.debug(f'[abus_tts_voxcpm.py] request_tts - line = {line}')

        output_voice_file = os.path.join(path_dubbing_folder(), path_new_filename(ext=".wav"))
        self.generate_audio(line, output_voice_file, ref_audio, ref_text, inference_mode, style, cfg_value, inference_timesteps)

        trimed_voice_file = path_add_postfix(output_voice_file, "_trimed")
        AbusAudio.trim_silence_file(output_voice_file, trimed_voice_file)
        ffmpeg_to_stereo(trimed_voice_file, output_file)

        try:
            os.remove(output_voice_file)
            os.remove(trimed_voice_file)
        except Exception as e:
            logger.error(f"[abus_tts_voxcpm.py] request_tts - error: {e}")
            return False
        return True


    def srt_to_voice(self, subtitle_file: str, output_file: str, ref_audio, ref_text, inference_mode, style, cfg_value, inference_timesteps, audio_format, progress=gr.Progress()):
        tts_subtitle_file = path_add_postfix(subtitle_file, f"-voxcpm", ".srt")
        AbusSpacy.process_subtitle_for_tts(subtitle_file, tts_subtitle_file)

        segments_folder = path_tts_segments_folder(subtitle_file)
        subs = pysubs2.load(tts_subtitle_file, encoding="utf-8")

        combined_audio = AudioSegment.empty()
        for i in progress.tqdm(range(len(subs)), desc='Generating...'):
            line = subs[i]
            next_line = subs[i+1] if i < len(subs)-1 else None

            if i == 0:
                combined_audio += AudioSegment.silent(duration=line.start)

            tts_segment_file = os.path.join(segments_folder, f'tts_{i+1}.{audio_format}')
            tts_result = self.request_tts(line.text, tts_segment_file, ref_audio, ref_text, inference_mode, style, cfg_value, inference_timesteps, audio_format)

            if tts_result == False:
                if next_line:
                    combined_audio += AudioSegment.silent(duration=next_line.start-line.start)
                continue

            combined_audio += AudioSegment.from_file(tts_segment_file)

            if next_line and len(combined_audio) < next_line.start:
                combined_audio += AudioSegment.silent(duration=next_line.start - len(combined_audio))
            elif next_line:
                AbusAudio.move_subtitle_start_preserve_duration(next_line, len(combined_audio))

        combined_audio.export(output_file, format=audio_format)
        cmd_delete_file(tts_subtitle_file)


    def text_to_voice(self, dubbing_text: str, output_file: str, ref_audio, ref_text, inference_mode, style, cfg_value, inference_timesteps, audio_format, progress=gr.Progress()):
        segments_folder = path_tts_segments_folder(output_file)

        use_punctuation = AbusText.has_punctuation_marks(dubbing_text)
        lines = AbusText.split_into_sentences(dubbing_text, use_punctuation)

        combined_audio = AudioSegment.empty()
        for i in progress.tqdm(range(len(lines)), desc='Generating...'):
            tts_segment_file = os.path.join(segments_folder, f'tts_{i+1:06}.{audio_format}')
            tts_result = self.request_tts(lines[i], tts_segment_file, ref_audio, ref_text, inference_mode, style, cfg_value, inference_timesteps, audio_format)
            if tts_result == False:
                continue
            combined_audio += AudioSegment.from_file(tts_segment_file)

        combined_audio.export(output_file, format=audio_format)


    def _prepare_reference(self, ref_audio):
        # 앞뒤 무음 트림 후 wav 로 저장 (VoxCPM은 reference를 파일 경로로 받는다).
        # trim_silence_file()은 확장자와 무관하게 mp3로 내보내므로 format을 직접 지정한다.
        prepared = os.path.join(path_dubbing_folder(), path_new_filename(ext=".wav"))
        AbusAudio.trim_silence_audio(ref_audio).export(prepared, format="wav")
        return prepared


    def infer_single(self, dubbing_text: str, output_file, ref_audio, ref_text, inference_mode, style, cfg_value, inference_timesteps, audio_format: str, progress=gr.Progress()):
        self.set_random_seed()

        prepared_ref = None
        if inference_mode != VOXCPM_MODE_DESIGN:
            prepared_ref = self._prepare_reference(ref_audio)
        ref_text = (ref_text or "").strip()

        subtitle_file = None
        if AbusText.is_subtitle_format(dubbing_text):
            subs = pysubs2.SSAFile.from_string(dubbing_text)
            subtitle_file = os.path.join(path_dubbing_folder(), path_new_filename(f".{subs.format}"))
            subs.save(subtitle_file)

        try:
            if subtitle_file:
                self.srt_to_voice(subtitle_file, output_file, prepared_ref, ref_text, inference_mode, style, cfg_value, inference_timesteps, audio_format, progress)
            else:
                self.text_to_voice(dubbing_text, output_file, prepared_ref, ref_text, inference_mode, style, cfg_value, inference_timesteps, audio_format, progress)
        finally:
            if prepared_ref:
                cmd_delete_file(prepared_ref)
            self.release_cuda_memory()
