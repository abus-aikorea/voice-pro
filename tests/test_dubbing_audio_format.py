"""Dubbing paths should agree with the encoder even when the source format differs."""

import ast
import logging
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

with patch.dict(sys.modules, {"structlog": Mock()}):
    from app.abus_files import FileManager
    from app.abus_path import path_add_postfix, sanitize_filename


def load_controller(mix, replace, split):
    # Load the controller without importing Gradio or the model runtimes.
    source = Path(__file__).resolve().parents[1] / "app" / "gradio_gulliver.py"
    tree = ast.parse(source.read_text(encoding="utf-8"))
    controller = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "GradioGulliver")
    namespace = dict(
        os=os, UserConfig=object, logger=logging.getLogger("dubbing-test"),
        path_add_postfix=path_add_postfix, sanitize_filename=sanitize_filename,
        ffmpeg_mix_audio=mix, ffmpeg_replace_audio=replace, demucs_split_file=split,
    )
    exec(compile(ast.Module(body=[controller], type_ignores=[]), str(source), "exec"), namespace)
    cls = namespace["GradioGulliver"]
    return cls.__new__(cls)


class DubbingAudioFormatTests(unittest.TestCase):
    def setUp(self):
        self.mix, self.replace = Mock(), Mock()
        self.split = Mock(return_value=("music.wav", "vocals.wav"))
        self.studio = load_controller(self.mix, self.replace, self.split)
        self.studio.fm = FileManager()
        self.studio.has_video = False
        self.studio.ms_voice_manager = Mock()
        self.studio.ms_voice_manager.get_voice.return_value.getLanguageName.return_value = "English"
        self.studio.edge_tts = Mock()

    def test_uploaded_mp3_with_flac_selected(self):
        studio = self.studio
        studio.fm.set_split("Source.audio", "clip.v1.mp3")
        video, mix = studio._edge_tts_text("hello", "voice", 0, 0, 0, "flac")
        self.assertEqual(mix, "clip.v1_mixed_English.flac")
        self.assertEqual(studio.edge_tts.text_to_voice.call_args.args[1], "clip.v1_English.flac")
        self.assertEqual(studio.fm.get_dubbing("voice.audio"), "clip.v1_English.flac")
        self.mix.assert_called_once_with("clip.v1_English.flac", "music.wav", mix, 0, 0, "flac")
        self.assertEqual(studio.fm.get_split("Source.audio"), "clip.v1.mp3")
        self.assertIsNone(video)
        self.replace.assert_not_called()

    def test_switch_format_after_video_upload(self):
        studio = self.studio
        studio.has_video = True
        studio.fm.set_split("Source.audio", "clip.flac")
        studio.fm.set_split("Source.video", "clip.mp4")
        studio.voxcpm_tts = Mock()
        video, mix = studio._voxcpm_tts_single("hello", "", None, "", "design", "", 2, 10, "mp3")
        self.assertEqual((video, mix), ("clip_VoxCPM2.mp4", "clip_mixed_VoxCPM2.mp3"))
        self.assertEqual(studio.voxcpm_tts.infer_single.call_args.args[1], "clip_VoxCPM2.mp3")
        self.replace.assert_called_once_with("clip.mp4", mix, video, shortest=False)

    def test_remux_cannot_overwrite_the_voice_track(self):
        # An audio file with cover art can be registered as Source.video.
        studio = self.studio
        studio.has_video = True
        studio.fm.set_split("Source.audio", "clip.wav")
        studio.fm.set_split("Source.video", "clip.MP3")
        video, mix = studio._edge_tts_text("hello", "voice", 0, 0, 0, "mp3")
        voice = studio.fm.get_dubbing("voice.audio")
        self.assertEqual(voice, studio.edge_tts.text_to_voice.call_args.args[1])
        self.assertEqual(Path(voice).suffix, ".mp3")
        self.assertEqual(len({name.lower() for name in [voice, video, mix]}), 3)

    def test_stems_use_a_supported_encoder(self):
        for level, model in [(1, "htdemucs"), (2, "htdemucs_ft")]:
            for suffix, expected in [("m4a", "wav"), ("MP3", "mp3"), ("flac", "flac"), ("ogg", "ogg")]:
                with self.subTest(level=level, suffix=suffix):
                    source = f"clip.{suffix}"
                    self.studio._denoise(source, level)
                    self.split.assert_called_with(source, "", model, expected)


if __name__ == "__main__":
    unittest.main()
