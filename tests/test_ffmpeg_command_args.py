"""FFmpeg paths must stay single arguments even when they contain shell syntax."""

import importlib.util
import json
import logging
import sys
import types
import unittest
from pathlib import Path
from unittest import mock


def load_ffmpeg_module():
    source = Path(__file__).resolve().parents[1] / "app" / "abus_ffmpeg.py"
    dependencies = {
        "ffmpeg": types.ModuleType("ffmpeg"),
        "gradio": types.ModuleType("gradio"),
        "structlog": types.ModuleType("structlog"),
    }
    dependencies["gradio"].Progress = lambda: None
    dependencies["structlog"].get_logger = lambda: logging.getLogger("ffmpeg-test")
    with mock.patch.dict(sys.modules, dependencies):
        spec = importlib.util.spec_from_file_location("abus_ffmpeg_test", source)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return module


class FFmpegCommandTests(unittest.TestCase):
    def test_cover_art_is_not_a_video_track(self):
        ffmpeg = load_ffmpeg_module()
        audio = {"codec_type": "audio"}
        cover = {"codec_type": "video", "disposition": {"attached_pic": 1}}
        video = {"codec_type": "video", "disposition": {"attached_pic": 0}}
        for streams, expected in [
            ([audio, cover], (True, False)),
            ([cover, audio, video], (True, True)),
            ([video, cover], (False, True)),
            ([{"codec_type": "video"}], (False, True)),
        ]:
            with (
                self.subTest(streams=streams),
                mock.patch.object(ffmpeg.shutil, "which", return_value="ffprobe"),
                mock.patch.object(ffmpeg.subprocess, "run") as run,
            ):
                run.return_value.stdout = json.dumps({"streams": streams})
                self.assertEqual(ffmpeg.ffmpeg_codec_type(__file__), expected)
                command = run.call_args.args[0]
                self.assertIn("stream_disposition=attached_pic", command[command.index("-show_entries") + 1])

    def test_media_paths_are_single_subprocess_arguments(self):
        ffmpeg = load_ffmpeg_module()
        media_path = 'clip$(touch $MARKER).mp4'
        calls = {
            "replace_audio": lambda: ffmpeg.ffmpeg_replace_audio(media_path, "audio.wav", "output.mp4"),
            "extract_audio": lambda: ffmpeg.ffmpeg_extract_audio(media_path, "output.wav"),
            "mix_audio": lambda: ffmpeg.ffmpeg_mix_audio(media_path, "audio.wav", "output.flac", 0, 0),
            "convert_audio": lambda: ffmpeg.ffmpeg_convert_audio(media_path, "output.wav", "wav"),
            "to_mono": lambda: ffmpeg.ffmpeg_to_mono(media_path, "left.wav", "right.wav"),
            "to_stereo": lambda: ffmpeg.ffmpeg_to_stereo(media_path, "stereo.wav"),
            "volume_control": lambda: ffmpeg.ffmpeg_volume_control(media_path, "output.wav", 3),
            "trim_seconds": lambda: ffmpeg.ffmpeg_trim_seconds(media_path, "output.wav", 5),
        }
        with (
            mock.patch.object(ffmpeg.subprocess, "run") as run,
            mock.patch.object(ffmpeg.os, "system", side_effect=AssertionError("shell command used")),
        ):
            for name, call in calls.items():
                with self.subTest(operation=name):
                    run.reset_mock()
                    call()
                    run.assert_called_once()
                    command = run.call_args.args[0]
                    self.assertIsInstance(command, list)
                    self.assertEqual(command[0], "ffmpeg")
                    self.assertIn(media_path, command)
                    self.assertTrue(all(isinstance(argument, str) for argument in command))
                    self.assertFalse(run.call_args.kwargs.get("shell", False))


if __name__ == "__main__":
    unittest.main()
