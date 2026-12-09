from src.config import UserConfig
from app.abus_path import *
from app.abus_genuine import *
from app.abus_files import *
from app.abus_ffmpeg import *
from app.abus_tts_voxcpm import *


import gradio as gr

import src.ui as ui
from src.i18n.i18n import I18nAuto
i18n = I18nAuto()

import structlog
logger = structlog.get_logger()


VOXCPM_DEFAULT_CFG = 2.0
VOXCPM_DEFAULT_TIMESTEPS = 10


class GradioVoxCPM:
    def __init__(self, user_config: UserConfig):
        self.user_config = user_config
        self.tts = VoxCPMInference()

    def gradio_workspace_folder(self):
        cmd_open_explorer(path_workspace_folder())

    def gradio_temp_folder(self):
        cmd_open_explorer(path_gradio_folder())

    def gradio_upload_file(self, file_obj):
        if file_obj is not None:
            return self._read_file(file_obj if isinstance(file_obj, str) else file_obj.name)
        return "No file uploaded"

    def gradio_voxcpm_default(self):
        return [VOXCPM_MODE_CLONE, "", VOXCPM_DEFAULT_CFG, VOXCPM_DEFAULT_TIMESTEPS, "mp3"]

    def gradio_tts_dubbing_single(self, dubbing_text: str, ref_audio, ref_transcript, inference_mode, style, cfg_value, inference_timesteps, audio_format: str):
        if not (dubbing_text and dubbing_text.strip()):
            gr.Warning(i18n("Input error"))
            return None, None
        if inference_mode != VOXCPM_MODE_DESIGN and not ref_audio:
            gr.Warning(i18n("Please select a voice or upload reference audio, or use Voice Design mode."))
            return None, None
        if inference_mode == VOXCPM_MODE_ULTIMATE and not (ref_transcript and ref_transcript.strip()):
            gr.Warning(i18n("This mode needs the exact transcript of the reference audio."))
            return None, None
        if inference_mode == VOXCPM_MODE_DESIGN and not (style and style.strip()):
            gr.Warning(i18n("Voice Design needs a voice description in the Style field."))
            return None, None

        logger.debug(f"[gradio_tts_voxcpm.py] gradio_tts_dubbing_single - mode = {inference_mode}, input_text: {dubbing_text}")
        try:
            dubbing_file = os.path.join(path_dubbing_folder(), path_new_filename(f".{audio_format}"))
            self.tts.infer_single(dubbing_text.strip(), dubbing_file, ref_audio, ref_transcript, inference_mode, style,
                                  cfg_value, inference_timesteps, audio_format)
            return dubbing_file, dubbing_file
        except Exception as e:
            logger.error(f"[gradio_tts_voxcpm.py] gradio_tts_dubbing_single - error: {e}")
            raise gr.Error(f'{e}', duration=None)

    def _read_file(self, filepath):
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                return file.read()
        except UnicodeDecodeError:
            return "Error: The file is not a valid text file or uses an unsupported encoding."
        except IOError:
            return "Error: Unable to read the file."
