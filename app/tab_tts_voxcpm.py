import os
import sys
import platform

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)


import gradio as gr
from src.config import UserConfig

import src.ui as ui
from src.i18n.i18n import I18nAuto
i18n = I18nAuto()

from app.gradio_tts_voxcpm import *
from app.gradio_voice_celeb import *



def tts_voxcpm_tab(user_config: UserConfig):
    tts = GradioVoxCPM(user_config)
    reference_voice = GradioCelebVoice(user_config)
    subtitle_exts = [ '.ass', '.ssa', '.srt', '.mpl2', '.tmp', '.vtt', '.microdvd', '.json']

    with gr.Row():
        with gr.Column(scale=4) as vox_voice_group:
            with gr.Group():
                gr.HTML(f'<center><h4>{i18n("Voice")}</h4></center>')
                vox_language_radio = gr.Radio(choices=reference_voice.gradio_languages(), label=i18n("Language"), value="English")
                vox_voice_dropdown = gr.Dropdown(label=i18n("Voice"), choices=reference_voice.gradio_voices(), value=None)
                vox_reference_audio = gr.Audio(label="Reference Audio", sources=['upload', 'microphone'], type="filepath", interactive=True)
                vox_reference_transcript = gr.Textbox(label=i18n("Transcript"), interactive=True, max_lines=12, lines=6,
                                              placeholder=i18n("Only needed for Clone + Transcript mode"))
                vox_reference_image = gr.Image(label="Photo", type="filepath", interactive=False)
        with gr.Column(scale=8):
            with gr.Group():
                gr.HTML(f'<center><h4>{i18n("Script")}</h4></center>')
                dubbing_file_in = gr.File(label=i18n("Subtitle File"), type="filepath", file_count="single", file_types=subtitle_exts)
                dubbing_text_in = gr.Textbox(label=i18n("Source Text"), interactive=True, show_label=True, max_lines=24, buttons=["copy"],
                                                placeholder=i18n("Placeholder for Source Text"), lines=5)
            with gr.Group():
                gr.HTML(f'<center><h4>{i18n("Synthesized voice")}</h4></center>')
                dubbing_audio = gr.Audio(label=i18n("Audio"), type="filepath", interactive=False)
                dubbing_file_out = gr.File(label=i18n("File"), type="filepath", file_count="single", interactive=False)
            with gr.Row():
                workspace_button = gr.Button(value=i18n("🗂️ Open workspace folder"), variant="secondary")
                temp_button = gr.Button(value=i18n("🗀 Open Temp folder"), variant="secondary")
        with gr.Column(scale=4):
            with gr.Group():
                gr.HTML(f'<center><h4>{i18n("Speech Generation")}</h4></center>')
                vox_mode_choice = gr.Radio(choices=VOXCPM_MODE_CHOICES, label="Inference Mode", value=VOXCPM_MODE_CLONE)
                vox_style = gr.Textbox(label=i18n("Style"), lines=2, max_lines=4,
                                       placeholder=i18n("Optional, e.g. slightly faster, cheerful tone"))
                with gr.Accordion(i18n("Advanced Settings"), open=False):
                    vox_cfg = gr.Slider(1.0, 3.0, value=VOXCPM_DEFAULT_CFG, step=0.1, label="CFG", info=i18n("Higher follows the text and style more strictly"))
                    vox_timesteps = gr.Slider(4, 30, value=VOXCPM_DEFAULT_TIMESTEPS, step=1, label=i18n("Inference steps"), info=i18n("Higher is better quality but slower"))
                audio_format_radio = gr.Radio(label=i18n("Audio Format"), choices=["wav", "flac", "mp3"], value=user_config.get("audio_format", "mp3"))
                gr.Markdown(i18n("VoxCPM2 (2B, 30 languages incl. Korean). The model (~5GB) is downloaded on first use; an NVIDIA GPU with 8GB+ VRAM is recommended."))
            with gr.Row():
                vox_default_button = gr.ClearButton(value=i18n("Load Defaults"))
                vox_dubbing_button = gr.Button(value=i18n("Synthesis"), variant="primary")

    dubbing_file_in.upload(tts.gradio_upload_file,
                        inputs=[dubbing_file_in],
                        outputs=[dubbing_text_in])

    workspace_button.click(tts.gradio_workspace_folder)
    temp_button.click(tts.gradio_temp_folder)

    vox_language_radio.change(reference_voice.gradio_change_language,
                        inputs=[vox_language_radio],
                        outputs=[vox_voice_dropdown])

    vox_voice_dropdown.change(reference_voice.gradio_change_voice,
                            inputs=[vox_voice_dropdown],
                            outputs=[vox_reference_audio, vox_reference_transcript, vox_reference_image]
                            ).then(voxcpm_mode_for_transcript,
                                   inputs=[vox_mode_choice, vox_reference_transcript],
                                   outputs=[vox_mode_choice])

    vox_reference_audio.clear(reference_voice.gradio_clear_voice,
                      inputs=None,
                      outputs=[vox_reference_transcript, vox_reference_image]
                      ).then(voxcpm_mode_for_transcript,
                             inputs=[vox_mode_choice, vox_reference_transcript],
                             outputs=[vox_mode_choice])

    vox_mode_choice.change(voxcpm_mode_ui,
                           inputs=[vox_mode_choice],
                           outputs=[vox_voice_group, vox_reference_transcript, vox_style])

    vox_default_button.click(tts.gradio_voxcpm_default,
                        outputs=[vox_mode_choice, vox_style, vox_cfg, vox_timesteps, audio_format_radio])

    vox_dubbing_button.click(tts.gradio_tts_dubbing_single,
                inputs=[dubbing_text_in, vox_reference_audio, vox_reference_transcript, vox_mode_choice, vox_style, vox_cfg, vox_timesteps, audio_format_radio],
                outputs=[dubbing_audio, dubbing_file_out])
