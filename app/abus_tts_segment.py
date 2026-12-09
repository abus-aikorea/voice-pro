"""Shared per-line audio handling for the TTS engines, done in memory.

Every engine used to turn each synthesized line into audio through several
separate ffmpeg/ffprobe processes (decode, trim, re-encode to 48kHz stereo,
decode again to append). Process start-up is cheap on a clean machine but can
take seconds per launch where security software scans every executable start,
which made dubbing a few hundred lines take far longer than the synthesis
itself. Here the lines are decoded with soundfile (libsndfile, MP3 included),
trimmed, resampled with soxr and appended in memory; ffmpeg runs once, when the
final file is written (and not at all for WAV).
"""
import io
import os

import numpy as np
import soundfile as sf
import soxr
from pydub import AudioSegment

from app.abus_audio import AbusAudio

import structlog
logger = structlog.get_logger()


TARGET_SR = 48000
TARGET_CHANNELS = 2


def _to_frames(samples) -> np.ndarray:
    """Any array-like (numpy, torch tensor, list) -> float32 array shaped (frames, channels)."""
    if hasattr(samples, "detach"):          # torch.Tensor
        samples = samples.detach().cpu().numpy()
    x = np.asarray(samples, dtype=np.float32)
    if x.ndim == 1:
        return x[:, None]
    if x.ndim == 2 and x.shape[0] <= 2 and x.shape[1] > 2:   # (channels, frames) as torchaudio uses
        return x.T
    return x


def audio_from_array(samples, sample_rate: int) -> AudioSegment:
    """float samples in [-1, 1] -> 16-bit AudioSegment at the given rate."""
    x = _to_frames(samples)
    pcm = (np.clip(x, -1.0, 1.0) * 32767.0).astype("<i2")
    return AudioSegment(data=pcm.tobytes(), sample_width=2, frame_rate=int(sample_rate), channels=x.shape[1])


def audio_from_bytes(data: bytes) -> AudioSegment:
    """Encoded audio (mp3 / wav / flac / ogg) in memory -> AudioSegment, without ffmpeg when possible."""
    try:
        x, sr = sf.read(io.BytesIO(data), dtype="float32", always_2d=True)
        return audio_from_array(x, sr)
    except Exception as e:
        logger.debug(f"[abus_tts_segment.py] audio_from_bytes - soundfile could not decode ({e}), using ffmpeg")
        return AudioSegment.from_file(io.BytesIO(data))


def audio_from_file(path: str) -> AudioSegment:
    try:
        x, sr = sf.read(path, dtype="float32", always_2d=True)
        return audio_from_array(x, sr)
    except Exception as e:
        logger.debug(f"[abus_tts_segment.py] audio_from_file - soundfile could not decode {path} ({e}), using ffmpeg")
        return AudioSegment.from_file(path)


def to_target_format(seg: AudioSegment) -> AudioSegment:
    """-> 48kHz, stereo, 16-bit (what the per-line ffmpeg re-encode used to produce)."""
    seg = seg.set_sample_width(2)
    x = np.frombuffer(seg.raw_data, dtype="<i2").reshape(-1, seg.channels).astype(np.float32) / 32768.0
    if seg.frame_rate != TARGET_SR and len(x) > 0:
        x = soxr.resample(x, seg.frame_rate, TARGET_SR)
    if x.shape[1] == 1:
        x = np.repeat(x, TARGET_CHANNELS, axis=1)
    elif x.shape[1] > TARGET_CHANNELS:
        x = x[:, :TARGET_CHANNELS]
    return audio_from_array(x, TARGET_SR)


def finish_segment(seg: AudioSegment) -> AudioSegment:
    """Trim leading/trailing silence, then convert to 48kHz stereo."""
    return to_target_format(AbusAudio.trim_silence_audio(seg))


def save_segment(seg: AudioSegment, path: str):
    ext = os.path.splitext(path)[1].lower().lstrip(".") or "wav"
    seg.export(path, format=ext)     # pydub writes WAV itself; other formats go through ffmpeg


def silence(duration_ms) -> AudioSegment:
    return AudioSegment.silent(duration=max(0, int(duration_ms)), frame_rate=TARGET_SR).set_channels(TARGET_CHANNELS)


class AudioTimeline:
    """Appends 48kHz stereo 16-bit chunks without re-copying everything on each append
    (pydub's `a += b` copies the whole track every time, which grows quadratically)."""

    def __init__(self):
        self._chunks = []
        self._frames = 0

    def add(self, seg: AudioSegment):
        if seg.frame_rate != TARGET_SR or seg.channels != TARGET_CHANNELS or seg.sample_width != 2:
            seg = to_target_format(seg)
        self._chunks.append(seg.raw_data)
        self._frames += int(seg.frame_count())

    def add_silence(self, duration_ms):
        frames = int(round(max(0, duration_ms) * TARGET_SR / 1000.0))
        if frames:
            self._chunks.append(b"\x00" * (frames * TARGET_CHANNELS * 2))
            self._frames += frames

    def __len__(self):
        # same rounding as pydub's len(AudioSegment): milliseconds
        return round(1000 * (self._frames / TARGET_SR))

    def to_audio(self) -> AudioSegment:
        return AudioSegment(data=b"".join(self._chunks), sample_width=2, frame_rate=TARGET_SR, channels=TARGET_CHANNELS)

    def export(self, output_file: str, audio_format: str):
        self.to_audio().export(output_file, format=audio_format)


def _save_line(seg, segments_folder, name):
    if segments_folder:
        try:
            save_segment(seg, os.path.join(segments_folder, f"{name}.wav"))
        except Exception as e:
            logger.warning(f"[abus_tts_segment.py] could not save segment {name}: {e}")


def subtitle_to_audio(subs, synthesize_line, segments_folder=None, progress=None) -> AudioTimeline:
    """Synthesize subtitle events in order, keeping each line at its start time.

    synthesize_line(text) returns a finished AudioSegment, or None to leave the line silent.
    When a line runs past the next line's start, the next line is pushed back but keeps its
    duration (AbusAudio.move_subtitle_start_preserve_duration), as before.
    """
    timeline = AudioTimeline()
    indices = range(len(subs))
    for i in (progress.tqdm(indices, desc='Generating...') if progress is not None else indices):
        line = subs[i]
        next_line = subs[i+1] if i < len(subs)-1 else None

        if i == 0:
            timeline.add_silence(line.start)

        seg = synthesize_line(line.text)
        if seg is None:
            if next_line:
                timeline.add_silence(next_line.start - line.start)
            continue

        _save_line(seg, segments_folder, f"tts_{i+1}")
        timeline.add(seg)

        if next_line and len(timeline) < next_line.start:
            timeline.add_silence(next_line.start - len(timeline))
        elif next_line:
            AbusAudio.move_subtitle_start_preserve_duration(next_line, len(timeline))
    return timeline


def lines_to_audio(lines, synthesize_line, segments_folder=None, progress=None) -> AudioTimeline:
    """Synthesize plain-text lines back to back. synthesize_line(index, text) -> AudioSegment | None."""
    timeline = AudioTimeline()
    indices = range(len(lines))
    for i in (progress.tqdm(indices, desc='Generating...') if progress is not None else indices):
        seg = synthesize_line(i, lines[i])
        if seg is None:
            continue
        _save_line(seg, segments_folder, f"tts_{i+1:06}")
        timeline.add(seg)
    return timeline
