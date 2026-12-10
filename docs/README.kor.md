<!--
    title: Voice-Pro: 궁극의 AI 음성 변환 및 다국어 번역 도구
    description: 유튜브 비디오 처리, 음성 인식, 번역, 다국어 지원 텍스트 음성 변환을 위한 강력한 AI 기반 웹 애플리케이션
    keywords: AI 음성 변환, 유튜브 번역, 자막 생성, 음성 텍스트 변환, 텍스트 음성 변환, 음성 복제, 다국어 번역, ElevenLabs 대체
    author: ABUS
    version: 4.2.1
    last-updated: 2026-12-10
    product-type: AI 멀티미디어 처리 소프트웨어
    platforms: Windows
    technology-stack: Whisper, Edge-TTS, Gradio, CUDA, Faster-Whisper, Whisper-Timestamped, E2-TTS, F5-TTS, YouTube Downloader, Demucs, MDX-Net, CosyVoice, VoxCPM2, kokoro, uv
    license: LGPL
-->


<h1 align="center">
Voice-Pro
</h1>

<p align="center">
  <i align="center">최고의 AI 음성인식, 번역 및 다국어 더빙 솔루션 🚀</i>
</p>

<h4 align="center">
  <a href="https://deepwiki.com/abus-aikorea/voice-pro">
    <img alt="Ask DeepWiki.com" src="https://deepwiki.com/badge.svg" style="height: 20px;">
  </a>
  <a href="https://www.youtube.com/channel/UCbCBWXuVbk-OBp9T4H5JjAA">
    <img src="https://img.shields.io/badge/youtube-d95652.svg?style=flat-square&logo=youtube" alt="youtube" style="height: 20px;">
  </a>
  <a href="https://www.buymeacoffee.com/abus">
    <img src="https://www.buymeacoffee.com/assets/img/custom_images/orange_img.png" alt="Buy Me a Coffee" style="height: 20px;">
  </a>
  <a href="https://github.com/abus-aikorea/voice-pro/releases">
    <img src="https://img.shields.io/github/v/release/abus-aikorea/voice-pro" alt="release" style="height: 20px;">
  </a>
  <a href="https://github.com/abus-aikorea/voice-pro/stargazers">
    <img alt="GitHub Repo stars" src="https://img.shields.io/github/stars/abus-aikorea/voice-pro">
  </a>  
</h4>

<p align="center">
    <img src="images/main_page_crop.kor.jpg?raw=true" alt="Dubbing Studio"/>
</p>
<br />


## 🎙️ 음성 인식, 번역 및 더빙을 위한 AI 기반 웹 애플리케이션

<p>  
  <a href="README.kor.md">
    <img src="https://flagcdn.com/16x12/kr.png" alt="South Korea Flag" style="vertical-align: middle;"> 한국어
  </a> ∙ 
  <a href="README.eng.md">
    <img src="https://flagcdn.com/16x12/us.png" alt="United Kingdom Flag" style="vertical-align: middle;"> English
  </a> ∙ 
  <a href="README.zh.md">
    <img src="https://flagcdn.com/16x12/cn.png" alt="China Flag" style="vertical-align: middle;"> 中文简体
  </a> ∙ 
  <a href="README.tw.md">
    <img src="https://flagcdn.com/16x12/tw.png" alt="Taiwan Flag" style="vertical-align: middle;"> 中文繁體
  </a> ∙ 
  <a href="README.jpn.md">
    <img src="https://flagcdn.com/16x12/jp.png" alt="Japan Flag" style="vertical-align: middle;"> 日本語
  </a> ∙ 
  <a href="README.deu.md">
    <img src="https://flagcdn.com/16x12/de.png" alt="Germany Flag" style="vertical-align: middle;"> Deutsch
  </a> ∙ 
  <a href="README.spa.md">
    <img src="https://flagcdn.com/16x12/es.png" alt="Spain Flag" style="vertical-align: middle;"> Español
  </a> ∙ 
  <a href="README.por.md">
    <img src="https://flagcdn.com/16x12/pt.png" alt="Portugal Flag" style="vertical-align: middle;"> Português
  </a>
</p>


Voice-Pro는 멀티미디어 콘텐츠 제작을 혁신하는 최첨단 웹 앱입니다. YouTube 비디오 다운로드, 음성 분리, 음성 인식, 번역, 텍스트-음성 변환(TTS)을 하나의 강력한 도구로 통합하여 창작자, 연구자, 다국어 전문가에게 이상적인 솔루션을 제공합니다.

- 🔊 최고 수준의 음성 인식: **Whisper**, **Faster-Whisper**, **Whisper-Timestamped**
- 🎤 제로샷 음성 복제: **F5-TTS**, **E2-TTS**, **CosyVoice** (**Fun-CosyVoice3** 포함 — 한국어 및 8개 언어 추가 지원), **VoxCPM2** (한국어 포함 30개 언어, 텍스트 설명만으로 목소리를 만드는 Voice Design 지원)
- 📢 다국어 텍스트-음성 변환: **Edge-TTS**, **kokoro** (본인의 키로 **Azure TTS** 사용 가능 — 아래 "Azure 서비스" 섹션 참조)
- 🎥 YouTube 처리 및 오디오 추출: **yt-dlp**
- 🌍 100개 이상의 언어에 대한 즉시 번역: **Deep-Translator** (본인의 키로 **Azure Translator** 사용 가능)


**ElevenLabs**의 강력한 대안으로, Voice-Pro는 팟캐스터, 개발자, 창작자들에게 고급 음성 솔루션을 제공합니다.


## ⚠️ 주의 사항
- [WeConnect](https://www.wctokyoseoul.com) 개발 작업으로 인해 Voice-Pro의 개발 및 업데이트는 당분간 불가능합니다.
- 우리는 Voice-Pro의 모든 코드를 공개하였고 완전 무료로 변경하였습니다. Voice-Pro는 이제 누구나 자유롭게 배포 및 변형이 가능합니다.
- NVIDIA GPU를 갖춘 Windows 환경에서 잘 작동합니다. Mac, Linux 에서의 동작은 확인하지 못했습니다.
- 요청사항은 [![GitHub Issues](https://img.shields.io/github/issues/abus-aikorea/voice-pro)](https://github.com/abus-aikorea/voice-pro/issues) 혹은 [![GitHub Discussions](https://img.shields.io/github/discussions/abus-aikorea/voice-pro)](https://github.com/abus-aikorea/voice-pro/discussions) 페이지에 남겨주세요.
- **문제 해결**: 대부분의 경우, `installer_files` 폴더를 삭제한 후 `start.bat`를 다시 실행하면 문제가 해결됩니다 (클린 재설치는 몇 분이면 완료되며, `model/`에 다운로드된 AI 모델은 그대로 유지됩니다). 오류는 WebUI에서 닫을 때까지 유지되는 빨간색 토스트로 표시됩니다.



## 📰 뉴스 및 히스토리

<details open>
<summary>version 4.2.1</summary>

- 🎤 VoxCPM2가 선택한 모드에서 쓰는 입력칸만 보여줍니다 (음성 생성 탭과 더빙 스튜디오):
  - **Voice Design**에서는 참조 음성 입력칸을 숨기고, 스타일 칸이 필수인 목소리 설명 칸으로 바뀝니다.
  - **Clone + Transcript**에서는 이 모드가 쓰지 않는 스타일 칸을 숨깁니다. 전에는 스타일 문장이 그대로 붙어 음성에 영향을 줄 수 있었습니다.
  - 대본이 있는 샘플 음성을 고르면 **Clone + Transcript**(참조 음성과 가장 비슷함)로 바뀌고, 참조 오디오를 지우면 **Clone**으로 돌아갑니다.
  - CFG와 추론 단계는 접힌 **고급 설정** 안으로 옮겼습니다.
- ⬆️ 업데이트: `git pull` 후 **start.bat** 또는 **update.bat**을 실행하세요 (Mac/Linux는 `.sh`).

</details>

<details>
<summary>version 4.2.0</summary>

- 🎤 새 TTS 엔진 **VoxCPM2** (OpenBMB, Apache-2.0): 한국어를 포함한 30개 언어의 제로샷 음성 복제, 48kHz 출력. 더빙 스튜디오와 음성 생성 탭에서 쓸 수 있으며 **Clone**, **Clone + Transcript** (참조 음성과 가장 비슷함), **Voice Design** (참조 음성 없이 말로 목소리를 설명) 세 가지 모드를 지원합니다. 모델(약 5GB)은 처음 사용할 때 내려받습니다.
- ⚡ 모든 TTS 엔진에서 더빙이 훨씬 빨라졌습니다. 자막 한 줄마다 ffmpeg을 여러 번 실행하던 것을 메모리에서 처리하도록 바꿔, 최종 파일을 만들 때 한 번만 실행합니다. 보안 프로그램 때문에 프로그램 실행이 느린 PC에서 효과가 가장 크며, 이런 PC에서 Edge-TTS 더빙이 매우 느려지던 문제가 해결됩니다.
- 🔁 Edge-TTS: 서비스가 응답 없이 끊은 줄은 자동으로 다시 시도합니다. 그래도 실패한 줄은 더빙 전체를 멈추지 않고 경고와 함께 건너뛰며, 서비스 자체가 멈춘 경우에만 안내 메시지와 함께 중단합니다.
- 🛠️ 수정: 한국어 Windows에서 Demucs 음성 분리가 마지막에 `cp949` "codec can't decode" 오류로 실패하던 문제를 고쳤습니다.
- 📦 spaCy 언어 모델(예: `en_core_web_lg`, `ko_core_news_lg`, 각각 수백 MB)을 실행할 때마다 다시 받지 않고, `model/spacy`에 한 번만 내려받습니다.
- 🎙️ CosyVoice가 긴 줄을 여러 조각으로 합성할 때 마지막 조각만 남던 문제를 고쳐 문장 전체를 유지하고, kokoro는 줄마다 파이프라인을 다시 만들지 않습니다.
- ⬆️ F5-TTS를 **1.2.0**, Azure Speech SDK를 **1.53.1**로 업데이트했습니다.
- ⬆️ 업데이트: `git pull` 후 **start.bat** 또는 **update.bat**을 실행하세요 (Mac/Linux는 `.sh`). 새 패키지는 자동으로 설치됩니다.

</details>

<details>
<summary>version 4.1.1</summary>

- 🛠️ 수정: `start.bat`이 "installer_files is not writable by the current user"라는 잘못된 오류로 멈추던 문제를 고쳤습니다 (v4.1.0에서 생긴 버그).
- 🌐 회사망 등 제한된 네트워크에서 설치가 더 안정적입니다. 동시 다운로드 수를 줄이고 타임아웃과 재시도를 늘렸으며, 설치가 실패하면 최대 3번까지 자동으로 다시 시도합니다. 이미 받은 패키지는 남아 있어 `start.bat`을 다시 실행하면 처음부터가 아니라 이어서 설치합니다.
- 📦 `bitsandbytes`를 더 이상 설치하지 않습니다. F5-TTS 학습에만 필요하고 Voice-Pro 사용에는 필요 없는 패키지이며, 55MB가 넘는 다운로드가 회사망에서 자주 실패했습니다.
- 🌍 Google이 차단하던 네트워크(429 / CAPTCHA, 예: 회사 네트워크)에서도 무료 번역이 다시 됩니다. translate.google.com 웹 페이지가 직접 호출하는 엔드포인트를 사용해 요청 한 번에 자막을 최대 50줄씩 보내므로, 120줄 자막도 몇 초면 번역됩니다. API 키나 추가 설정은 필요 없고, 이 엔드포인트가 실패하면 기존 방식으로 자동 전환합니다.
- 🌍 Google이 네트워크를 차단하면 무료(Google) 번역이 줄마다 재시도하며 최대 30분 가까이 기다리던 문제를 고쳤습니다. 이제 몇십 초 안에 중단하고 해결 방법을 안내합니다: 잠시 후 또는 다른 네트워크에서 다시 시도하거나, `.env`에 Azure Translator를 설정하세요(무료 등급: 월 200만 자).
- ⬆️ 업데이트: `git pull` 후 **start.bat** 또는 **update.bat**을 실행하세요 (Mac/Linux는 `.sh`). v4.1.0에서 "not writable" 오류로 멈췄다면 `installer_files`를 지울 필요는 없습니다.

</details>

<details>
<summary>version 4.1</summary>

- 📥 **YouTube 다운로드 정상화**: yt-dlp를 **2026.12.6**으로 업데이트했고, 이제 YouTube가 요구하는 JavaScript 런타임(**Deno** + yt-dlp-ejs)이 다른 패키지와 함께 자동으로 설치됩니다. 따로 설치할 것은 없습니다. 로그인이나 연령 확인이 필요한 영상은 Voice-Pro 폴더에 `cookies.txt`(Netscape 형식)를 넣으면 받을 수 있습니다(이제 모든 OS에서 동작).
- 🎬 번역 음성이 원본 영상보다 길어도 더빙 영상에서 끝부분이 잘리지 않습니다.
- ⏱️ 자막 기반 TTS에서 줄을 뒤로 밀 때 각 줄의 원래 길이를 유지합니다 (Edge, Azure, F5, CosyVoice, kokoro, RVC).
- 🚨 Demucs 음성 분리가 실패하면 ffmpeg의 알기 어려운 "No such file" 오류 대신 실제 원인을 보여줍니다.
- 📝 VTT 자막이 표준 `WEBVTT` 헤더를 사용합니다 (플레이어·외부 도구 호환성 향상). BOM이나 헤더 문구가 있는 파일도 올바르게 읽습니다.
- 🖥️ GPU 자동 감지에 `nvidia-smi`도 사용해, 내장 GPU와 NVIDIA GPU가 함께 있는 노트북이 CPU 모드로 설치되던 문제를 고쳤습니다. 시작할 때 감지된 GPU와 드라이버 버전을 보여줍니다.
- 🛠️ 설치: 설치 전에 설치 폴더의 쓰기 권한을 확인하고(이전에 관리자/sudo 권한으로 설치한 경우 해결 방법 안내), `configure.sh`가 Linux에 필요한 빌드 도구(cmake, pkg-config, Python 헤더)를 설치합니다.
- 🖥️ Gradio **6.33**, edge-tts **7.4**로 업데이트했습니다. UI의 Noto Sans 폰트가 정상적으로 표시됩니다.
- ⬆️ 기존 사용자: 새 코드를 받은 뒤(`git pull` 또는 릴리스 다운로드) **update.bat**(`update.sh`)을 실행하세요.

</details>

<details>
<summary>version 4.0</summary>

- ⚡ **설치 프로그램을 Miniconda/pip에서 [uv](https://docs.astral.sh/uv/)로 마이그레이션** — 커밋된 `uv.lock`을 기반으로 훨씬 빠르고 완전히 재현 가능한 설치. 모든 것이 `installer_files/` 안에 유지됩니다 (uv, Python, 패키지).
- 🐍 런타임 업그레이드: **Python 3.12, Torch 2.8.0+cu128 (RTX 50 시리즈 지원), Gradio 6.20**.
- 🎙️ 최신 ASR 스택: **faster-whisper 1.2.1** (large-v3-turbo, distil-large-v3.5), openai-whisper 20250625, whisper-timestamped 1.15.9. whisperX는 제거되었습니다 (해당 의존성 핀이 Gradio 6 업그레이드를 막았기 때문이며, 기존 설정은 faster-whisper로 자동 대체됩니다).
- 🗣️ 최신 TTS 스택: **F5-TTS 1.1.21**, kokoro 0.9.4, edge-tts 7.x, 그리고 새로 벤더링한 **CosyVoice** (업스트림 main).
- 🇰🇷 새로운 선택형 TTS 모델: **Fun-CosyVoice3-0.5B** — 한국어를 포함한 9개 언어 지원, CosyVoice 탭에서 선택 가능 (최초 사용 시 공식 HF 저장소에서 다운로드).
- 🧹 CUDA Toolkit과 Visual Studio Build Tools가 **더 이상 필요하지 않습니다** — 모든 의존성이 사전 빌드된 휠로 제공되며, PyTorch가 CUDA 런타임을 포함합니다.
- 🛡️ **제한된 환경 / 회사 PC**에 친화적: 관리자 권한 불필요 — ffmpeg가 설치되어 있지 않으면 `start.bat`이 휴대용 **ffmpeg**를 자동 다운로드하고, Whisper 모델 다운로드는 중단/손상된 전송 후 자동 복구되며, 네트워크가 무료 Google 엔드포인트를 속도 제한하면 번역이 백오프와 함께 자동 재시도합니다 (실패한 줄은 보고되고 원문이 유지됩니다).
- 🚨 **이제 오류가 WebUI에 표시됩니다**: 모든 실패는 닫을 때까지 화면에 유지되는 빨간색 오류 토스트로 표시되며 (이전에는 놓치기 쉬운 10초짜리 경고였음), 흔한 원인(ffmpeg 누락, 미디어 미등록 등)에 대해 조치 가능한 메시지를 제공합니다.
- 🖥️ UI: **Gradio 6**로 마이그레이션 (모든 탭에 전체 너비 레이아웃 적용, 자막 트랙이 비디오 플레이어에 직접 표시됨).
- 🧽 `uninstall.bat`은 더 이상 관리자 권한이 필요 없고 강제 재부팅도 하지 않습니다. `uninstall.bat silent`는 무인 실행됩니다.

</details>

<details>
<summary>version 3.2</summary>

- 우리는 지난 몇달간 [WeConnect](https://www.wctokyoseoul.com) 개발에 집중하느라 Voice-Pro를 전혀 관리하지 못했습니다. 
- 앞으로도 이같은 상황이 당분간 계속될 것 같기 때문에, Voice-Pro의 모든 코드를 공개하기로 결정하였습니다.
- [WeConnect](https://www.wctokyoseoul.com) 는 글로벌 문화 교류를 위한 애플리케이션입니다.
- 전 세계 각지의 사람들과 연결하여 의미 있는 문화 교류, 언어 학습, 국제적 우정을 쌓을 수 있도록 합니다.

<p align="center">
    <img src="images/Hotpot 0.png?raw=true" alt="ScreenShot 0" width="18%"/>
    <img src="images/Hotpot 1.png?raw=true" alt="ScreenShot 1" width="18%"/>
    <img src="images/Hotpot 2.png?raw=true" alt="ScreenShot 2" width="18%"/>
    <img src="images/Hotpot 3.png?raw=true" alt="ScreenShot 3" width="18%"/>
    <img src="images/Hotpot 4.png?raw=true" alt="ScreenShot 4" width="18%"/>
</p>

</details>

<details>
<summary>version 3.1</summary>

- 🪄 **F5-TTS**의 미세 조정 모델 지원
- 🌍 지원 언어 (한국어는 없음 ㅠㅠㅠ)
  - <img src="https://flagcdn.com/16x12/us.png" alt="United Kingdom Flag" style="vertical-align: middle;"> English & <img src="https://flagcdn.com/16x12/cn.png" alt="China Flag" style="vertical-align: middle;"> Chinese: <a href="https://huggingface.co/SWivid/F5-TTS/tree/main/F5TTS_v1_Base"> SWivid/F5-TTS_v1 </a> 
  - <img src="https://flagcdn.com/16x12/fi.png" alt="Spain Flag" style="vertical-align: middle;"> Finnish: <a href="https://huggingface.co/AsmoKoskinen/F5-TTS_Finnish_Model"> AsmoKoskinen/F5-TTS_Finnish_Model </a> 
  - <img src="https://flagcdn.com/16x12/fr.png" alt="Spain Flag" style="vertical-align: middle;"> French: <a href="https://huggingface.co/RASPIAUDIO/F5-French-MixedSpeakers-reduced"> RASPIAUDIO/F5-French-MixedSpeakers-reduced </a> 
  - <img src="https://flagcdn.com/16x12/in.png" alt="Spain Flag" style="vertical-align: middle;"> Hindi: <a href="https://huggingface.co/SPRINGLab/F5-Hindi-24KHz"> SPRINGLab/F5-Hindi-24KHz </a>  
  - <img src="https://flagcdn.com/16x12/it.png" alt="Spain Flag" style="vertical-align: middle;"> Italian: <a href="https://huggingface.co/alien79/F5-TTS-italian"> alien79/F5-TTS-italian </a>  
  - <img src="https://flagcdn.com/16x12/jp.png" alt="Spain Flag" style="vertical-align: middle;"> Japanese: <a href="https://huggingface.co/Jmica/F5TTS/tree/main/JA_21999120"> Jmica/F5TTS/JA_21999120 </a>  
  - <img src="https://flagcdn.com/16x12/ru.png" alt="Spain Flag" style="vertical-align: middle;"> Russian: <a href="https://huggingface.co/hotstone228/F5-TTS-Russian"> hotstone228/F5-TTS-Russian </a> 
  - <img src="https://flagcdn.com/16x12/es.png" alt="Spain Flag" style="vertical-align: middle;"> Spanish: <a href="https://huggingface.co/jpgallegoar/F5-Spanish"> jpgallegoar/F5-Spanish </a> 
  
</details>

<details>
<summary>버전 3.0</summary>

- 🔥 **AI Cover** 기능이 제거되었습니다.  
- 🚀 **m-bain/whisperX** 지원이 추가되었습니다.  

</details>

<details>
<summary>버전 2.0</summary>

- 🐍 Python 3.10.15, Torch 2.5.1+cu124, Gradio 5.14.0으로 제작되었습니다.  
- 🆓 무료 체험은 최대 **60초** 길이의 미디어를 지원합니다.  
- 🔥 **AI Cover** 기능이 추가되었습니다.  
- 🎤 **CosyVoice** 및 **kokoro** 지원이 도입되었습니다.  
- ⏳ 초기 실행 시 **CozyVoice2-0.5B (9GB)**를 다운로드하며, 네트워크 속도에 따라 1시간 이상 걸릴 수 있습니다.  
- 🎧 음성 복제를 위한 음성 샘플은 지속적으로 업데이트됩니다.  
- 📝 문장별 자연스러운 번역 및 TTS를 위해 **spaCy**가 추가되었습니다.  
- ☁️ 구독 버전은 **Microsoft Azure** 번역기 및 TTS를 포함합니다.  
- 🏪 구독 버전은 구독 기간 동안 **무제한 사용** (60초 제한 없음)을 제공하며, [![Shopify](https://img.shields.io/badge/Shopify-7ab55c.svg?style=flat-square&logo=shopify&logoColor=white)](https://r17wvy-t2.myshopify.com)에서 구매할 수 있습니다.  

</details>

## 🎥 YouTube Showcase

<table style="border-collapse: collapse; width: 100%;">
  <tr>
    <td style="padding: 10px; border: none;" align="center">
      <a href="https://youtu.be/scC5CicZ6G0" style="text-decoration: none; color: inherit;">
        <img src="https://img.youtube.com/vi/scC5CicZ6G0/hqdefault.jpg" alt="Demo Video 1" width="240" height="135" style="border-radius: 4px;">
        <br>
        <span style="font-size: 16px; font-weight: 600; color: #0f0f0f; line-height: 1.2;">Demo for Voice-Pro (v2.0)</span>
      </a>
    </td>
    <td style="padding: 10px; border: none;" align="center">
      <a href="https://youtu.be/Wfo7vQCD4no" style="text-decoration: none; color: inherit;">
        <img src="https://img.youtube.com/vi/Wfo7vQCD4no/hqdefault.jpg" alt="Demo Video 2" width="240" height="135" style="border-radius: 4px;">
        <br>
        <span style="font-size: 16px; font-weight: 600; color: #0f0f0f; line-height: 1.2;">F5-TTS: Voice Cloning</span>
      </a>
    </td>
    <td style="padding: 10px; border: none;" align="center">
      <a href="https://youtu.be/GOzCDj4MCpo" style="text-decoration: none; color: inherit;">
        <img src="https://img.youtube.com/vi/GOzCDj4MCpo/hqdefault.jpg" alt="Demo Video 3" width="240" height="135" style="border-radius: 4px;">
        <br>
        <span style="font-size: 16px; font-weight: 600; color: #0f0f0f; line-height: 1.2;">Live Transcription & Translation</span>
      </a>
    </td>
    <td style="padding: 10px; border: none;" align="center">
      <a href="https://youtu.be/YdAq80wjtuQ" style="text-decoration: none; color: inherit;">
        <img src="https://img.youtube.com/vi/YdAq80wjtuQ/hqdefault.jpg" alt="Demo Video 4" width="240" height="135" style="border-radius: 4px;">
        <br>
        <span style="font-size: 16px; font-weight: 600; color: #0f0f0f; line-height: 1.2;">Multi-Lingual Voice Cloning: Korean - German</span>
      </a>
    </td>
  </tr>
  <tr>
    <td style="padding: 10px; border: none;" align="center">
      <a href="https://youtu.be/Tu2okoHY174" style="text-decoration: none; color: inherit;">
        <img src="https://img.youtube.com/vi/Tu2okoHY174/hqdefault.jpg" alt="Demo Video 5" width="240" height="135" style="border-radius: 4px;">
        <br>
        <span style="font-size: 16px; font-weight: 600; color: #0f0f0f; line-height: 1.2;">Multi-Lingual Voice Cloning: English - Korean</span>
      </a>
    </td>
    <td style="padding: 10px; border: none;" align="center">
      <a href="https://youtu.be/dWCEwO56_7Y" style="text-decoration: none; color: inherit;">
        <img src="https://img.youtube.com/vi/dWCEwO56_7Y/hqdefault.jpg" alt="Demo Video 6" width="240" height="135" style="border-radius: 4px;">
        <br>
        <span style="font-size: 16px; font-weight: 600; color: #0f0f0f; line-height: 1.2;">Multi-Lingual Voice Cloning: Korean - Japanese</span>
      </a>
    </td>
    <td style="padding: 10px; border: none;" align="center">
      <a href="https://youtu.be/HXomwoKS3V4" style="text-decoration: none; color: inherit;">
        <img src="https://img.youtube.com/vi/HXomwoKS3V4/hqdefault.jpg" alt="Demo Video 7" width="240" height="135" style="border-radius: 4px;">
        <br>
        <span style="font-size: 16px; font-weight: 600; color: #0f0f0f; line-height: 1.2;">NVIDIA RTX Video Super-Resolution</span>
      </a>
    </td>
    <td style="padding: 10px; border: none;" align="center">
      <a href="https://youtu.be/lZK7pLJBHb4" style="text-decoration: none; color: inherit;">
        <img src="https://img.youtube.com/vi/lZK7pLJBHb4/hqdefault.jpg" alt="Demo Video 8" width="240" height="135" style="border-radius: 4px;">
        <br>
        <span style="font-size: 16px; font-weight: 600; color: #0f0f0f; line-height: 1.2;">AI Karaoke</span>
      </a>
    </td>
  </tr>
  <tr>
    <td style="padding: 10px; border: none;" align="center">
      <a href="https://youtu.be/Co70lh95EsQ" style="text-decoration: none; color: inherit;">
        <img src="https://img.youtube.com/vi/Co70lh95EsQ/hqdefault.jpg" alt="Demo Video 5" width="240" height="135" style="border-radius: 4px;">
        <br>
        <span style="font-size: 16px; font-weight: 600; color: #0f0f0f; line-height: 1.2;">Multi-Lingual Voice Cloning: English - Korean</span>
      </a>
    </td>
  </tr>    
</table>




## ⭐ 주요 기능

### 1. 더빙 스튜디오
- YouTube 비디오 다운로드 및 오디오 추출
- **Demucs**를 사용한 음성 분리
- 음성 인식 및 번역을 위한 100개 이상의 언어 지원

### 2. 음성 기술
- **음성을 텍스트로:** **Whisper**, **Faster-Whisper**, **Whisper-Timestamped**
- **텍스트를 음성으로:** 
  - **Edge-TTS**: 100개 이상의 언어, 400개 이상의 음성
  - **E2-TTS**, **F5-TTS**, **CosyVoice**, **VoxCPM2**: 제로샷 클로닝
  - **kokoro**: HuggingFace TTS 아레나에서 2위

### 3. 실시간 번역
- 즉각적인 음성 인식
- 실시간 다국어 번역
- 사용자 정의 가능한 오디오 입력



## 🤖 웹UI

### `더빙 스튜디오` 탭
- 통합 허브: YouTube 다운로드, 소음 제거, 자막, 번역, TTS
- ffmpeg 호환 형식 모두 지원
- 출력 옵션: WAV, FLAC, MP3
- 100개 이상 언어에 대한 자막 및 인식
- 속도, 볼륨, 피치 조절 가능한 TTS
<p align="center"><img style="width: 90%; height: 90%" src="images/main_page.kor.jpg?raw=true" alt="다국어 음성 변환 및 자막 생성 웹UI 인터페이스"/></p>

### `Whisper 자막` 탭
- 자막 전용: 90개 이상 언어
- 비디오와 통합된 자막 표시
- 단어 단위 하이라이트 및 소음 제거 옵션

### `번역` 탭
- 100개 이상 언어 번역
- 자막 파일 지원 (ASS, SSA, SRT 등)
- 실시간 음성 인식 및 번역
<p align="center"><img style="width: 90%; height: 90%" src="images/live_translation_bbc.jpg?raw=true" alt="실시간 음성 인식 및 번역 웹UI"/></p>

### `음성 생성` 탭
- 옵션: **Edge-TTS**, **F5-TTS**, **CosyVoice**, **VoxCPM2**, **kokoro**
- 유명인 목소리로 팟캐스트 및 다국어 지원
<p align="center"><img style="width: 90%; height: 90%" src="images/tts_f5_multi.jpg?raw=true" alt="음성 복제 기술을 활용한 팟캐스트 제작 웹UI"/></p>


## 🎤✨ 참조 음성

- 추가하고 싶은 음성은 [Issues](https://github.com/abus-aikorea/voice-pro/issues/50) 페이지에서 요청해 주세요. 

<details>
<summary>
English
</summary> <br />

<table>
  <tr>
    <td align="center"><img src="celebrities30sREADME/English/Andrew Bustamante.jpg" width="150"><br>Andrew Bustamante</td>
    <td align="center"><img src="celebrities30sREADME/English/Andrew Huberman.jpg" width="150"><br>Andrew Huberman</td>
    <td align="center"><img src="celebrities30sREADME/English/Avi Loeb.jpg" width="150"><br>Avi Loeb</td>
    <td align="center"><img src="celebrities30sREADME/English/Ben Shapiro.jpg" width="150"><br>Ben Shapiro</td>
    <td align="center"><img src="celebrities30sREADME/English/Brett Johnson.jpg" width="150"><br>Brett Johnson</td>
    <td align="center"><img src="celebrities30sREADME/English/Brian Keating.jpg" width="150"><br>Brian Keating</td>
  </tr>
  <tr>
    <td align="center"><img src="celebrities30sREADME/English/Coffeezilla.jpg" width="150"><br>Coffeezilla</td>
    <td align="center"><img src="celebrities30sREADME/English/Dan Carlin.jpg" width="150"><br>Dan Carlin</td>
    <td align="center"><img src="celebrities30sREADME/English/David Buss.jpg" width="150"><br>David Buss</td>
    <td align="center"><img src="celebrities30sREADME/English/David Fravor.jpg" width="150"><br>David Fravor</td>
    <td align="center"><img src="celebrities30sREADME/English/David Kipping.jpg" width="150"><br>David Kipping</td>
    <td align="center"><img src="celebrities30sREADME/English/Dennis Whyte.jpg" width="150"><br>Dennis Whyte</td>
  </tr>
  <tr>
    <td align="center"><img src="celebrities30sREADME/English/Donald Hoffman.jpg" width="150"><br>Donald Hoffman</td>
    <td align="center"><img src="celebrities30sREADME/English/Donald Trump.jpg" width="150"><br>Donald Trump</td>
    <td align="center"><img src="celebrities30sREADME/English/Douglas Murray.jpg" width="150"><br>Douglas Murray</td>
    <td align="center"><img src="celebrities30sREADME/English/Duncan Trussell.jpg" width="150"><br>Duncan Trussell</td>
    <td align="center"><img src="celebrities30sREADME/English/Elon Musk.jpg" width="150"><br>Elon Musk</td>
    <td align="center"><img src="celebrities30sREADME/English/Garry Nolan.jpg" width="150"><br>Garry Nolan</td>
  </tr>
  <tr>
    <td align="center"><img src="celebrities30sREADME/English/Jack Barsky.jpg" width="150"><br>Jack Barsky</td>
    <td align="center"><img src="celebrities30sREADME/English/James Sexton.jpg" width="150"><br>James Sexton</td>
    <td align="center"><img src="celebrities30sREADME/English/Jeff Bezos.jpg" width="150"><br>Jeff Bezos</td>
    <td align="center"><img src="celebrities30sREADME/English/Joe Rogan.jpg" width="150"><br>Joe Rogan</td>
    <td align="center"><img src="celebrities30sREADME/English/John Mearsheimer.jpg" width="150"><br>John Mearsheimer</td>
    <td align="center"><img src="celebrities30sREADME/English/Jordan Peterson.jpg" width="150"><br>Jordan Peterson</td>
  </tr>
  <tr>
    <td align="center"><img src="celebrities30sREADME/English/Kanye 'Ye' West.jpg" width="150"><br>Kanye 'Ye' West</td>
    <td align="center"><img src="celebrities30sREADME/English/Mark Zuckerberg.jpg" width="150"><br>Mark Zuckerberg</td>
    <td align="center"><img src="celebrities30sREADME/English/Michael Levin.jpg" width="150"><br>Michael Levin</td>
    <td align="center"><img src="celebrities30sREADME/English/Michael Saylor.jpg" width="150"><br>Michael Saylor</td>
    <td align="center"><img src="celebrities30sREADME/English/Michio Kaku.jpg" width="150"><br>Michio Kaku</td>
    <td align="center"><img src="celebrities30sREADME/English/MrBeast.jpg" width="150"><br>MrBeast</td>
  </tr>
  <tr>
    <td align="center"><img src="celebrities30sREADME/English/Nick Lane.jpg" width="150"><br>Nick Lane</td>
    <td align="center"><img src="celebrities30sREADME/English/Paul Rosolie.jpg" width="150"><br>Paul Rosolie</td>
    <td align="center"><img src="celebrities30sREADME/English/Ryan Graves.jpg" width="150"><br>Ryan Graves</td>
    <td align="center"><img src="celebrities30sREADME/English/Sam Altman.jpg" width="150"><br>Sam Altman</td>
    <td align="center"><img src="celebrities30sREADME/English/Sam Harris.jpg" width="150"><br>Sam Harris</td>
    <td align="center"><img src="celebrities30sREADME/English/Stephen Wolfram.jpg" width="150"><br>Stephen Wolfram</td>
  </tr>
  <tr>
    <td align="center"><img src="celebrities30sREADME/English/Tucker Carlson.jpg" width="150"><br>Tucker Carlson</td>
    <td align="center"><img src="celebrities30sREADME/English/Vitalik Buterin.jpg" width="150"><br>Vitalik Buterin</td>
    <td align="center"><img src="celebrities30sREADME/English/Yuval Harari.jpg" width="150"><br>Yuval Harari</td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>
</details>


<details>
<summary>
Chinese
</summary> <br />

<table>
  <tr>
    <td align="center"><img src="celebrities30sREADME/Chinese/Dilraba Dilmurat.jpg" width="150"><br>迪丽热巴 (Dílì Rèbā)</td>
    <td align="center"><img src="celebrities30sREADME/Chinese/Jolin Tsai.jpg" width="150"><br>蔡依林 (Cài Yīlín)</td>
    <td align="center"><img src="celebrities30sREADME/Chinese/Kris Wu.jpg" width="150"><br>吴亦凡 (Wú Yìfán)</td>
    <td align="center"><img src="celebrities30sREADME/Chinese/Li Yifeng.jpg" width="150"><br>李易峰 (Lǐ Yìfēng)</td>
    <td align="center"><img src="celebrities30sREADME/Chinese/Yang Mi.jpg" width="150"><br>杨幂 (Yáng Mì)</td>
    <td align="center"><img src="celebrities30sREADME/Chinese/Zhao Liying.jpg" width="150"><br>赵丽颖 (Zhào Lìyǐng)</td>
  </tr>
</table>
</details>


<details>
<summary>
Korean
</summary> <br />

<table>
  <tr>
    <td align="center"><img src="celebrities30sREADME/Korean/BTS Jin.jpg" width="150"><br>BTS 진 (Jin)</td>
    <td align="center"><img src="celebrities30sREADME/Korean/BTS RM.jpg" width="150"><br>BTS RM</td>
    <td align="center"><img src="celebrities30sREADME/Korean/IU.jpg" width="150"><br>IU (아이유)</td>
    <td align="center"><img src="celebrities30sREADME/Korean/LeeByungHun.jpg" width="150"><br>이병헌</td>
    <td align="center"><img src="celebrities30sREADME/Korean/LeeJungJae.jpg" width="150"><br>이정재</td>
    <td align="center"><img src="celebrities30sREADME/Korean/YouJaeSuk.jpg" width="150"><br>유재석</td>
  </tr>
</table>
</details>


<details>
<summary>
Japanese
</summary> <br />

<table>
  <tr>
    <td align="center"><img src="celebrities30sREADME/Japanese/Ayase Haruka.jpg" width="150"><br>綾瀬はるか (Ayase Haruka)</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>
</details>
<br />


## 💻 시스템 요구사항
- **OS:** Windows 10/11 (64비트), Linux, Mac (Apple Silicon)
- **GPU:** 최신 드라이버가 설치된 NVIDIA GPU (570 이상 권장; RTX 50 시리즈 지원). CUDA Toolkit 설치는 필요하지 않습니다.
- **VRAM:** 4GB 이상 (8GB 이상 권장)
- **RAM:** 4GB 이상
- **저장소:** 20GB 이상 여유 공간
- **인터넷:** 필수



## 📀 설치

**configure.bat** 및 **start.bat**으로 Voice-Pro를 쉽게 설치하세요. (Mac/Linux 에서는 configure.sh 및 start.sh)

### 1. 패키지 준비
- [![GitHub Release](https://img.shields.io/github/v/release/abus-aikorea/voice-pro)](https://github.com/abus-aikorea/voice-pro/)에서 최신 릴리스 다운로드 (**Source code (zip)**)
```bash
git clone https://github.com/abus-aikorea/voice-pro.git
```

### 2. 설치 및 실행
1. 🚀 **configure.bat** (선택 사항)
   - git과 ffmpeg를 시스템 전역에 설치 (CUDA Toolkit / Visual Studio는 더 이상 필요하지 않음)
   - 관리자 권한 필요; 최초 1회만 실행
   - 관리자 권한이 없다면? 건너뛰세요 — **start.bat**이 휴대용 ffmpeg를 자동으로 다운로드합니다
2. 🚀 **start.bat**
   - Voice-Pro 웹UI 실행
   - 첫 실행 시 uv + Python 3.12를 다운로드하고 lockfile에서 모든 의존성을 설치 (몇 시간이 아니라 몇 분 소요), 이후 AI 모델 다운로드 (~10GB — 이 부분이 가장 오래 걸림)
   - GPU/CPU는 자동 감지됨; `GPU_CHOICE` 환경 변수(`G`=NVIDIA, `C`=CPU)로 지정하거나 `installer_files\gpu_choice.txt`를 삭제하여 변경 가능
   - 문제 발생 시 **installer_files** 삭제 후 재실행

### 3. 업데이트
- 🚀 **update.bat**: Python 환경을 커밋된 lockfile과 정확히 일치하도록 재동기화 (빠름)

### 4. 제거
- **uninstall.bat** 실행 또는 폴더 삭제 (휴대용 설치)
- 관리자 권한 불필요; 무인 제거는 `silent`를 추가하세요 (`uninstall.bat silent`)
- `installer_files` 폴더만 제거되며, `model/`과 `workspace/` 폴더는 그대로 유지됩니다


## 🔑 Azure 서비스 (선택 사항, .env)

기본적으로 Voice-Pro는 **무료** 서비스를 사용합니다: 번역에는 Deep-Translator(Google의 무료 웹 엔드포인트), 음성 합성에는 Edge-TTS를 사용합니다. 본인의 **Microsoft Azure** 구독이 있다면 두 기능 모두 Azure API로 전환할 수 있습니다:

1. 프로젝트 루트에서 `.env.example`을 `.env`로 복사합니다:
   ```bash
   copy .env.example .env     # Windows
   cp .env.example .env       # Mac/Linux
   ```
2. Azure 자격 증명을 입력합니다:
   ```ini
   # Azure Speech Service (TTS)
   AZURE_SPEECH_KEY=your_azure_speech_key_here
   AZURE_SPEECH_REGION=eastus

   # Azure Translator Service
   AZURE_TRANSLATOR_KEY=your_azure_translator_key_here
   AZURE_TRANSLATOR_ENDPOINT=https://your-translator-resource.cognitiveservices.azure.com/
   AZURE_TRANSLATOR_REGION=eastus
   ```
3. Voice-Pro를 재시작합니다. 시작 시 유효한 키가 자동으로 감지되어 번역은 **Azure Translator**로 전환되고, 음성 생성의 첫 번째 탭이 **Azure-TTS**가 됩니다.

**어떤 경우에 설정할 가치가 있나요?**
- 🏢 **회사 / 제한된 네트워크**: 보안 장비가 무료 `translate.google.com` 엔드포인트를 속도 제한하거나 차단하는 경우가 많아, 긴 자막 번역이 느려지거나 실패할 수 있습니다. Voice-Pro는 백오프와 함께 재시도하고 실패한 줄은 원문을 유지하지만 (실패 건수와 함께 경고가 표시됩니다), Azure Translator를 사용하면 이 문제를 완전히 피할 수 있습니다.
- 🗣️ 더 높은 품질의 일관된 TTS 음성과 더 높은 요청 한도.
- `.env`는 개인 키가 포함되어 있으므로 버전 관리에 **절대 커밋하지 마세요**.


## ❓사용팁

#### Browser가 자동으로 실행되지 않는 경우
- Windows-Commnad 창을 종료하고, start.bat 을 다시 실행하거나
- Browser를 직접 실행하고, Windows-Command 창에 표시된 주소(예, **http://127.0.0.1:7870** )를 주소창에 입력합니다.

#### CUDA Out-Of-Memory 오류가 발생하는 경우
- 윈도우 작업관리자 - 성능 탭에서 GPU 메모리 상태를 확인하세요. 
- Denoise 레벨을 0 또는 1 로 설정하세요. Denoise 레벨 2 는 8GB 이상의 GPU 메모리를 필요로 합니다.
- Compute Type 을 int 타입으로 설정하세요. float 타입의 품질이 더 좋지만 더 많은 GPU 메모리를 요구합니다.

#### 자막의 품질을 높이려면?
- 자막의 품질은 더 큰 Whisper 모델을 사용할 수록 좋아지는 경향은 있지만, 꼭 그런것은 아닙니다. large >  medium > small > base > tiny 
- Compute Type 중에서는 float 타입의 성능이 좋습니다. int 타입은 모델 양자화를 통해 GPU사용량을 낮추고 속도를 높인 모델입니다. 반면, 성능은 떨어집니다. 
- Denoise 레벨을 높이면 배경음을 더 많이 제거하고, 남아있는 보이스만 음성인식에 사용하게 됩니다. 항상 좋은 결과를 보장하지는 않습니다.

#### YouTube 다운로드가 실패하는 경우
- YouTube는 자주 바뀝니다. 최신 코드를 받은 뒤(`git pull`) **update.bat**(`update.sh`)을 실행해 최신 yt-dlp를 설치하세요.
- 로그인이나 연령 확인이 필요한 영상은 브라우저에서 YouTube 쿠키를 `cookies.txt`(Netscape 형식)로 내보내 Voice-Pro 폴더(`start.bat`이 있는 폴더)에 넣으세요.


## 🚨 공지
- Voice-Pro의 모든 코드를 공개하였습니다. 완전 무료로 사용가능합니다.
- [WeConnect](https://www.wctokyoseoul.com)는 글로벌 문화 교류를 위한 커뮤니케이션 플랫폼입니다. 



## ⏳ 자막 제작, 번역, TTS를 위한 SaaS 플랫폼

아래 표는 자막 제작, 번역, 텍스트-음성 변환(TTS/더빙) 기능을 지원하는 SaaS 플랫폼을 정리한 것입니다. 비용은 2025년 4월 15일 기준 최신 가격 데이터를 바탕으로, 60분 분량의 한국어 영상에 대해 자막 생성, 영어 번역, 영어 더빙 처리를 포함하여 계산되었습니다.

| 플랫폼 | 자막 제작 | 번역 | TTS/더빙 | 60분 영상 처리 비용 (USD, 약) | 주요 기능 |
| --- | --- | --- | --- | --- | --- |
| **[Maestra](https://maestra.ai)** | ✅ | ✅ | ✅ | $23.70 | 125+ 언어, 실시간 자막, SEO 키워드 추출, 15분 무료 체험. |
| **[Kapwing](https://www.kapwing.com)** | ✅ | ✅ | ✅ | $30\~$40 (Pro 플랜, 분당) | AI 자막, 100+ 언어 번역, 자동 립싱크 더빙, 무료 티어 제공. |
| **[VEED.IO](https://www.veed.io)** | ✅ | ✅ | ❌ | $24\~$36 (Pro 플랜, 부분 처리) | 99.9% 정확도 자막, 인스타그램 최적화 자막, 직관적인 편집기. |
| **[HappyScribe](https://happyscribe.com)** | ✅ | ✅ | ✅ | $36\~$48 (종량제) | 120+ 언어, 전문 교정 옵션, 보안, 회의 전사. |
| **[Sonix](https://sonix.ai)** | ✅ | ✅ | ✅ | $30\~$40 (Standard 플랜) | 54+ 언어, 30분 무료 전사, YouTube/Zoom 통합. |
| **[Descript](https://descript.com)** | ✅ | ✅ | ✅ | $36\~$48 (Creator 플랜) | 텍스트 기반 편집, Overdub TTS, 필러 단어 제거, 1시간 무료 전사. |
| **[AppTek](https://apptek.ai)** | ✅ | ✅ | ✅ | 맞춤 가격 (문의) | 미디어 특화, 맞춤 모델, 메타데이터 생성, 클라우드 기반 Workbench. |
| **[Transkriptor](https://transkriptor.com)** | ✅ | ✅ | ❌ | $12\~$18 (종량제) | 100+ 언어, YouTube 링크 전사, 99% 정확도, 간단한 편집기. |

### 비용 계산 상세

- **[Maestra](https://maestra.ai)**: Premium 플랜 ($158/월, 1200 크레딧). 60분 영상: 자막 60 크레딧 + 번역 60 크레딧 + 더빙 60 크레딧 = 180 크레딧. 비용 = (180/1200) \* $158 = $23.70.
- **[Kapwing](https://www.kapwing.com)**: Pro 플랜 (\~$24/월, 제한된 분량). 자막+번역+더빙 분당 $0.50\~$0.67 추정 (분당 가격 트렌드 기반). 60분 비용: $30\~$40. 정확한 가격은 확인 필요.
- **[VEED.IO](https://www.veed.io)**: Pro 플랜 (\~$24/월). 자막+번역 분당 $0.40\~$0.60 추정. TTS 없음, 부분 처리. 60분 비용: $24\~$36. veed.io에서 확인.
- **[HappyScribe](https://happyscribe.com)**: 종량제 (전사 분당 \~$0.20, 번역 $0.20, 더빙 $0.20). 60분 비용: $36\~$48 (결합 서비스 가정). happyscribe.com에서 확인.
- **[Sonix](https://sonix.ai)**: Standard 플랜 (전사 시간당 \~$10, 번역/더빙 추가). 총 분당 $0.50\~$0.67 추정. 60분 비용: $30\~$40. sonix.ai에서 확인.
- **[Descript](https://descript.com)**: Creator 플랜 (\~$24/월, 제한된 시간). 자막+번역+더빙 분당 $0.60\~$0.80 추정. 60분 비용: $36\~$48. descript.com에서 확인.
- **[AppTek](https://apptek.ai)**: 기업용 맞춤 가격. 공개 분당 요금 없음. apptek.ai로 문의.
- **[Transkriptor](https://transkriptor.com)**: 종량제 (전사 분당 $0.05\~$0.10, 번역 유사). TTS 없음, 부분 처리. 60분 비용: $12\~$18. transkriptor.com에서 확인.

### 참고

- **60분 영상 처리 비용**: 비용은 60분 한국어 영상의 자막, 영어 번역, 영어 더빙(가능한 경우)을 처리하는 것을 가정하며, 근사치입니다. TTS 미지원 플랫폼(예: VEED.IO, Transkriptor)은 부분 처리 비용을 반영.
- **언어 지원**: 대부분 플랫폼은 한국어와 영어를 지원. 특정 언어 지원 여부는 각 웹사이트에서 확인.
- **사용 사례**:
  - 미디어/엔터테인먼트: AppTek, Maestra
  - 소셜 미디어: Kapwing, VEED.IO
  - 팟캐스트/인터뷰: Sonix, Descript
  - E-러닝/글로벌 콘텐츠: Transkriptor, HappyScribe
- **가격 업데이트**: 플랜 변경이나 프로모션으로 가격이 변동될 수 있음. 최신 정보는 공식 웹사이트에서 확인.
- 기여나 특정 사용 사례 추천을 위해 이 저장소에서 이슈를 열거나 풀 리퀘스트를 제출하세요!


<br />



## ☕ 기여

안녕하세요, 저는 Voice-Pro 팀의 David입니다.
저희 팀은 업계 최고의 AI 기술을 발굴하여 누구나 쉽고 편리하게 사용할 수 있도록 제공하고 있습니다.
저희는 설립된 지 1년밖에 되지 않은 한국의 작은 스타트업입니다. 여러분과 다른 창작자들이 훌륭한 콘텐츠를 제작할 수 있도록 열심히 노력하고 있습니다.
여러분의 ⭐⭐⭐⭐⭐ 리뷰는 저희 비즈니스가 여러분과 함께 성장하는 데 큰 도움이 됩니다. 저희 작은 팀을 지원해 주시면 감사하겠습니다.

감사합니다,
ABUS 고객 서비스

- 이 프로젝트에 참여하고 저희를 돕고 싶으시다면, 언제든지 [Issues](https://github.com/abus-aikorea/voice-pro/issues)를 생성해주세요.
- 문제가 발생하면, 이 프로젝트를 개선하기 위해 [Pull requests](https://github.com/abus-aikorea/voice-pro/pulls)를 제출해주세요.
- 모든 유형의 기여를 환영합니다.
- 구매, 비즈니스 파트너십, 기술 튜닝, 투자 및 기타 관련 문의는 이메일(<abus.aikorea@gmail.com>)로 문의해주세요.
- 이 프로젝트가 마음에 드시면, 이 저장소에 별표를 눌러주세요. 저희에게 매우 큰 도움이 될 것입니다. ⭐⭐⭐
- 기부를 통해 Voice-Pro를 후원할 수 있습니다.   
</a>
  <a href="https://www.buymeacoffee.com/abus">
  <img src="https://www.buymeacoffee.com/assets/img/custom_images/orange_img.png" alt="Buy Me a Coffee" style="height: 20px;">
</a>




## 📬 연락처
- Email: <abus.aikorea@gmail.com>
- Homepage (Korean): <https://www.wctokyoseoul.com>



## 🙏 Credits
* Demucs: <https://github.com/facebookresearch/demucs>
* yt-dlp: <https://github.com/yt-dlp/yt-dlp>
* Deno: <https://github.com/denoland/deno>
* gradio: <https://github.com/gradio-app/gradio>
* edge-TTS: <https://github.com/rany2/edge-tts>
* F5-TTS: <https://github.com/SWivid/F5-TTS.git>
* openai-whisper: <https://github.com/openai/whisper>
* faster-whisper: <https://github.com/SYSTRAN/faster-whisper>
* whisper-timestamped: <https://github.com/linto-ai/whisper-timestamped>
* CosyVoice: <https://github.com/FunAudioLLM/CosyVoice>
* Matcha-TTS: <https://github.com/shivammehta25/Matcha-TTS>
* VoxCPM: <https://github.com/OpenBMB/VoxCPM>
* kokoro: <https://github.com/hexgrad/kokoro>
* Deep-Translator: <https://github.com/nidhaloff/deep-translator>
* spaCy: <https://github.com/explosion/spaCy>
* uv: <https://github.com/astral-sh/uv>

## ©️ 저작권 정보
  <img src="images/ABUS-logo.jpg" width="100" height="100"> by [ABUS](https://www.wctokyoseoul.com)

