import os
import platform


import pysubs2
import re
import unicodedata

from pydub import AudioSegment
from pydub.silence import detect_leading_silence
import gradio as gr

from kokoro import KPipeline
import soundfile as sf

from app.abus_genuine import *
from app.abus_path import *
from app.abus_ffmpeg import *
from app.abus_voice_kokoro import *
from app.abus_text import *
from app.abus_nlp_spacy import *
from app.abus_audio import *
from app.abus_tts_segment import *

from phonemizer.backend.espeak.wrapper import EspeakWrapper


import structlog
logger = structlog.get_logger()


KOKORO_SAMPLE_RATE = 24000


class KokoroTTS:
    def __init__(self):      
        self.set_environment()        
        self._pipelines = {}     # lang_code -> KPipeline (building one loads the model, so do it once per language)
       
       
    @staticmethod
    def set_environment():
        system = platform.system()
        if system != "Windows":
            return
        
        # program_files = os.environ.get('PROGRAMFILES')
        # libespeak_ng_path = os.path.join(program_files, "eSpeak NG", "libespeak-ng.dll")

        espeak_path = os.path.join(path_model_folder(), "kokoro", "eSpeak NG")
        libespeak_ng_path = os.path.join(path_model_folder(), "kokoro", "eSpeak NG", "libespeak-ng.dll")
        espeak_ng_data_path = os.path.join(path_model_folder(), "kokoro", "eSpeak NG", "espeak-ng-data")
        espeak_ng_exe_path = os.path.join(path_model_folder(), "kokoro", "eSpeak NG", "espeak-ng.exe")
                
        user_path = os.environ.get('PATH', '')
        if espeak_path not in user_path:
            new_path = f"{user_path};{espeak_path}"
            os.environ['PATH'] = new_path
            logger.debug(f"[abus_tts_kokoro.py] set_environment - PATH에 다음 경로가 추가되었습니다: {espeak_path}")
            
            # 사용자 환경변수에 영구 저장
            import winreg
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment', 0, winreg.KEY_ALL_ACCESS)
            winreg.SetValueEx(key, 'PATH', 0, winreg.REG_EXPAND_SZ, new_path)
            winreg.CloseKey(key)               
        
        os.environ['PHONEMIZER_ESPEAK_LIBRARY'] = libespeak_ng_path        
        os.environ['PHONEMIZER_ESPEAK_PATH'] = espeak_ng_exe_path
        
        EspeakWrapper.set_library(libespeak_ng_path)
        EspeakWrapper.set_data_path(espeak_ng_data_path) # or './espeak-ng-data' 
         


    
    def _pipeline(self, lang_code):
        if lang_code not in self._pipelines:
            self._pipelines[lang_code] = KPipeline(lang_code=lang_code)
        return self._pipelines[lang_code]


    def synthesize_line(self, line: str, kokoro_voice, speed_factor):
        """One line -> trimmed 48kHz stereo AudioSegment (in memory), or None to leave it silent."""
        line = AbusText.normalize_text(line)
        if len(line) < 1:
            logger.warning(f"[abus_tts_kokoro.py] synthesize_line - error: no line")
            return None
        try:
            pipeline = self._pipeline(kokoro_voice.lang_code)
        except Exception as e:
            logger.error(f"[abus_tts_kokoro.py] synthesize_line - Failed to initialize KPipeline: {e}")
            return None

        generator = pipeline(line, voice=kokoro_voice.voice_code, speed=speed_factor, split_pattern=None)
        for gs, ps, audio in generator:    # split_pattern=None -> one chunk for the whole line
            if audio is None:
                return None
            return finish_segment(audio_from_array(audio, KOKORO_SAMPLE_RATE))
        return None


    def request_tts(self, line: str, output_file: str, kokoro_voice, speed_factor, audio_format):
        seg = self.synthesize_line(line, kokoro_voice, speed_factor)
        if seg is None:
            return False
        save_segment(seg, output_file)
        return True


    def srt_to_voice(self, subtitle_file: str, output_file: str, kokoro_voice, speed_factor, audio_format, progress=gr.Progress()):
        tts_subtitle_file = path_add_postfix(subtitle_file, f"-{kokoro_voice.display_name}", ".srt")
        AbusSpacy.process_subtitle_for_tts(subtitle_file, tts_subtitle_file)

        segments_folder = path_tts_segments_folder(subtitle_file)
        subs = pysubs2.load(tts_subtitle_file, encoding="utf-8")
        timeline = subtitle_to_audio(subs, lambda text: self.synthesize_line(text, kokoro_voice, speed_factor),
                                     segments_folder, progress)
        timeline.export(output_file, audio_format)
        cmd_delete_file(tts_subtitle_file)


    def text_to_voice(self, text: str, output_file: str, kokoro_voice, speed_factor, audio_format, progress=gr.Progress()):
        segments_folder = path_tts_segments_folder(output_file)
        use_punctuation = AbusText.has_punctuation_marks(text)
        lines = AbusText.split_into_sentences(text, use_punctuation)
        timeline = lines_to_audio(lines, lambda i, t: self.synthesize_line(t, kokoro_voice, speed_factor),
                                  segments_folder, progress)
        timeline.export(output_file, audio_format)


    def infer(self, text: str, output_file: str, kokoro_voice, speed_factor, audio_format, progress=gr.Progress()):
        logger.debug(f'[abus_tts_kokoro.py] infer - text = {text}')
        
        subtitle_file = None
        if AbusText.is_subtitle_format(text):
            subs = pysubs2.SSAFile.from_string(text)
            subtitle_file = os.path.join(path_dubbing_folder(), path_new_filename(f".{subs.format}"))
            subs.save(subtitle_file)
        
        if subtitle_file:    
            self.srt_to_voice(subtitle_file, output_file, kokoro_voice, speed_factor, audio_format, progress)
        else:
            self.text_to_voice(text, output_file, kokoro_voice, speed_factor, audio_format, progress)
            
