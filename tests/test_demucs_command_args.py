"""Demucs must receive media paths as arguments, not shell text."""

import ast
import logging
import os
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock


class DemucsCommandTests(unittest.TestCase):
    def test_media_path_is_a_single_subprocess_argument(self):
        source = Path(__file__).resolve().parents[1] / "app" / "abus_demucs.py"
        tree = ast.parse(source.read_text(encoding="utf-8"), filename=str(source))
        function = next(
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "demucs_split_file"
        )

        with tempfile.TemporaryDirectory() as workspace:
            namespace = {
                "os": os,
                "sys": sys,
                "subprocess": subprocess,
                "logger": logging.getLogger("demucs-test"),
                "gr": types.SimpleNamespace(Progress=lambda: None),
                "path_workspace_folder": lambda: workspace,
            }
            exec(compile(ast.Module(body=[function], type_ignores=[]), str(source), "exec"), namespace)
            media_path = 'clip$(touch $MARKER).wav'

            with mock.patch.object(subprocess, "Popen") as popen:
                process = popen.return_value.__enter__.return_value
                process.stderr = []
                process.wait.return_value = 1
                with self.assertRaises(RuntimeError):
                    namespace["demucs_split_file"](media_path, workspace, "htdemucs", "wav")

            popen.assert_called_once()
            command = popen.call_args.args[0]
            self.assertIsInstance(command, list)
            self.assertEqual(command[:3], [sys.executable, "-m", "demucs.separate"])
            self.assertIn(media_path, command)
            self.assertFalse(popen.call_args.kwargs.get("shell", False))


if __name__ == "__main__":
    unittest.main()
