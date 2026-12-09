import asyncio
import aiohttp
import edge_tts
import time
import pysubs2
import re
import unicodedata
import string

from pydub import AudioSegment
from pydub.silence import detect_leading_silence
import numpy as np
import gradio as gr

from app.abus_genuine import *
from app.abus_path import *
from app.abus_ffmpeg import *
from app.abus_text import *
from app.abus_nlp_spacy import *
from app.abus_audio import *
from app.abus_tts_segment import *

import structlog
logger = structlog.get_logger()

from edge_tts.exceptions import EdgeTTSException, NoAudioReceived, ConnectionClosedBeforeAudio

# The free Edge TTS service sometimes closes the connection for a moment (overload or rate limiting),
# usually after many lines in a row. Retry each line with backoff instead of aborting the whole job.
# edge-tts's own retry is turned off (max_retries=0) so the two do not multiply.
RETRY_DELAYS = (1, 2, 4, 8)         # seconds between attempts: 5 attempts, 15s of waiting at most per line
ABORT_AFTER_FAILED_LINES = 3        # consecutive lines that fail every attempt -> stop the job
FAILED_LINES_MESSAGE = ("Some lines could not be synthesized by Edge TTS and were left silent. "
                        "The free Edge TTS service may be busy or limiting your network - please try again later.")
SERVICE_DOWN_MESSAGE = ("Edge TTS keeps closing the connection, so speech generation was stopped. "
                        "The service may be busy or blocking your network: try again later or from another network, "
                        "or choose a different voice.")


class EdgeTTSUnavailable(RuntimeError):
    pass


def _ignore_connection_reset(loop, context):
    # Windows(Proactor 이벤트 루프)에서 서버가 이미 닫은 WebSocket을 정리할 때
    # "_call_connection_lost ... ConnectionResetError [WinError 10054]"가 ERROR로 찍히지만
    # 합성은 이미 끝난 뒤라 결과에 영향이 없다. 이 경우만 조용히 넘긴다.
    if isinstance(context.get("exception"), ConnectionResetError):
        logger.debug(f"[abus_tts_edge.py] ignored connection reset while closing: {context.get('message')}")
        return
    loop.default_exception_handler(context)


class EdgeTTS:
    def __init__(self):
        self._reset_stats()

    def _reset_stats(self):
        self.consecutive_failures = 0
        self.failed_lines = 0
        self.retries = 0
        self.started_at = time.time()

    def _report(self, total):
        logger.info(f"[abus_tts_edge.py] done - {total} lines in {time.time() - self.started_at:.1f}s, "
                    f"retries = {self.retries}, failed lines = {self.failed_lines}")
        if self.failed_lines > 0:
            gr.Warning(f"({self.failed_lines}/{total}) " + i18n(FAILED_LINES_MESSAGE), duration=None)

    @staticmethod
    def _prosody(rate, volume, pitch):
        return (f'+{rate}%' if rate >= 0 else f'{rate}%',
                f'+{volume}%' if volume >= 0 else f'{volume}%',
                f'+{pitch}Hz' if pitch >= 0 else f'{pitch}Hz')

    async def _synthesize_bytes(self, text, voice, rate=0, volume=0, pitch=0) -> bytes:
        asyncio.get_running_loop().set_exception_handler(_ignore_connection_reset)
        rate_options, volume_options, pitch_options = self._prosody(rate, volume, pitch)
        logger.debug(f'[abus_tts_edge.py] _synthesize_bytes - text = {text}, voice = {voice}, rate = {rate_options}, volume = {volume_options}, pitch = {pitch_options}')
        communicate = edge_tts.Communicate(text, voice, rate=rate_options, volume=volume_options, pitch=pitch_options, max_retries=0)
        audio = bytearray()
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio += chunk["data"]
        return bytes(audio)

    async def generate_audio(self, text, voice, output_file, rate=0, volume=0, pitch=0):
        # kept for callers that want an mp3 file (edge-tts returns mp3)
        with open(output_file, "wb") as f:
            f.write(await self._synthesize_bytes(text, voice, rate, volume, pitch))

    def _synthesize_with_retry(self, line, voice_name, speed_factor, volume_factor, semitones):
        """Returns the mp3 bytes, or None when this line should be skipped (left silent)."""
        for attempt in range(len(RETRY_DELAYS) + 1):
            try:
                data = asyncio.run(self._synthesize_bytes(line, voice_name, rate=speed_factor, volume=volume_factor, pitch=semitones))
                self.consecutive_failures = 0
                return data
            except NoAudioReceived as e:
                if not isinstance(e, ConnectionClosedBeforeAudio):
                    # the service answered but had nothing to say for this text (e.g. only symbols): retrying won't help
                    logger.warning(f"[abus_tts_edge.py] _synthesize_with_retry - no audio for line, skipped: {line!r}")
                    return None
                error = e
            except (EdgeTTSException, aiohttp.ClientError, OSError, asyncio.TimeoutError) as e:
                error = e
            if attempt < len(RETRY_DELAYS):
                delay = RETRY_DELAYS[attempt]
                self.retries += 1
                logger.warning(f"[abus_tts_edge.py] _synthesize_with_retry - attempt {attempt + 1} failed ({type(error).__name__}), retrying in {delay}s")
                time.sleep(delay)

        logger.error(f"[abus_tts_edge.py] _synthesize_with_retry - giving up on line {line!r}: {error}")
        self.failed_lines += 1
        self.consecutive_failures += 1
        if self.consecutive_failures >= ABORT_AFTER_FAILED_LINES:
            raise EdgeTTSUnavailable(i18n(SERVICE_DOWN_MESSAGE) + f" ({error})") from error
        return None


    def synthesize_line(self, line: str, voice_name: str, semitones, speed_factor, volume_factor):
        """One line -> trimmed 48kHz stereo AudioSegment (in memory), or None to leave it silent."""
        line = AbusText.normalize_text(line)
        if len(line) < 1:
            logger.warning(f"[abus_tts_edge.py] synthesize_line - error: no line")
            return None
        data = self._synthesize_with_retry(line, voice_name, speed_factor, volume_factor, semitones)
        if not data:
            return None
        return finish_segment(audio_from_bytes(data))


    def request_tts(self, line: str, output_file: str, voice_name: str, semitones, speed_factor, volume_factor, audio_format):
        seg = self.synthesize_line(line, voice_name, semitones, speed_factor, volume_factor)
        if seg is None:
            return False
        save_segment(seg, output_file)
        return True


    def srt_to_voice(self, subtitle_file: str, output_file: str, voice_name: str, semitones, speed_factor, volume_factor, audio_format, progress=gr.Progress()):
        tts_subtitle_file = path_add_postfix(subtitle_file, f"-{voice_name}", ".srt")
        AbusSpacy.process_subtitle_for_tts(subtitle_file, tts_subtitle_file)

        segments_folder = path_tts_segments_folder(subtitle_file)
        subs = pysubs2.load(tts_subtitle_file, encoding="utf-8")

        self._reset_stats()
        timeline = subtitle_to_audio(subs, lambda text: self.synthesize_line(text, voice_name, semitones, speed_factor, volume_factor),
                                     segments_folder, progress)
        timeline.export(output_file, audio_format)
        cmd_delete_file(tts_subtitle_file)
        self._report(len(subs))


    def text_to_voice(self, text: str, output_file: str, voice_name: str, semitones, speed_factor, volume_factor, audio_format, progress=gr.Progress()):
        segments_folder = path_tts_segments_folder(output_file)
        use_punctuation = AbusText.has_punctuation_marks(text)
        lines = AbusText.split_into_sentences(text, use_punctuation)

        self._reset_stats()
        timeline = lines_to_audio(lines, lambda i, t: self.synthesize_line(t, voice_name, semitones, speed_factor, volume_factor),
                                  segments_folder, progress)
        timeline.export(output_file, audio_format)
        self._report(len(lines))


    def infer(self, text: str, output_file: str, voice_name: str, semitones, speed_factor, volume_factor, audio_format, progress=gr.Progress()):
        logger.debug(f'[abus_tts_edge.py] infer - text = {text}')

        subtitle_file = None
        if AbusText.is_subtitle_format(text):
            subs = pysubs2.SSAFile.from_string(text)
            subtitle_file = os.path.join(path_dubbing_folder(), path_new_filename(f".{subs.format}"))
            subs.save(subtitle_file)

        if subtitle_file:
            self.srt_to_voice(subtitle_file, output_file, voice_name, semitones, speed_factor, volume_factor, audio_format, progress)
        else:
            self.text_to_voice(text, output_file, voice_name, semitones, speed_factor, volume_factor, audio_format, progress)
