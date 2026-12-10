<!--
    title: Voice-Pro：终极AI语音转换和多语言翻译工具
    description: 强大的AI驱动Web应用程序，用于YouTube视频处理、语音识别、翻译和多语言支持的文本到语音转换
    keywords: AI语音转换, YouTube翻译, 字幕生成, 语音转文本, 文本转语音, 语音克隆, 多语言翻译, ElevenLabs替代品
    author: ABUS
    version: 4.2.1
    last-updated: 2026-12-10
    product-type: AI多媒体处理软件
    platforms: Windows
    technology-stack: Whisper, Edge-TTS, Gradio, CUDA, Faster-Whisper, Whisper-Timestamped, E2-TTS, F5-TTS, YouTube Downloader, Demucs, MDX-Net, CosyVoice, VoxCPM2, kokoro, uv
    license: LGPL
-->

<h1 align="center">
Voice-Pro
</h1>

<p align="center">
  <i align="center">最佳AI语音识别、翻译和多语言配音解决方案 🚀</i>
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
    <img src="images/main_page_crop.zh.jpg?raw=true" alt="Dubbing Studio"/>
</p>
<br />

## 🎙️ 为语音识别、翻译和配音设计的AI驱动网络应用程序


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

Voice-Pro是一款革新多媒体内容制作的先进网页应用。它将YouTube视频下载、音频分离、语音识别、翻译和文本转语音(TTS)集成到一个强大的工具中，为创作者、研究人员和多语言专家提供理想的解决方案。

- 🔊 顶级语音识别: **Whisper**, **Faster-Whisper**, **Whisper-Timestamped**
- 🎤 零样本语音克隆: **F5-TTS**, **E2-TTS**, **CosyVoice**（包括 **Fun-CosyVoice3** — 支持韩语及另外8种语言）、**VoxCPM2**（支持包括韩语在内的 30 种语言，并可仅凭文字描述生成声音的 Voice Design）
- 📢 多语言文本转语音: **Edge-TTS**, **kokoro**（可选 **Azure TTS**，使用您自己的密钥 — 参见下方"Azure服务"章节）
- 🎥 YouTube处理与音频提取: **yt-dlp**
- 🌍 超过100种语言的即时翻译: **Deep-Translator**（可选 **Azure Translator**，使用您自己的密钥）


作为**ElevenLabs**的强大替代方案，Voice-Pro为播客主持人、开发者和创作者提供高级语音解决方案。

## ⚠️ 请注意
- 由于[WeConnect](https://www.wctokyoseoul.com)开发工作，Voice-Pro的开发和更新暂时无法进行。
- 我们已经公开了所有Voice-Pro代码并完全免费。Voice-Pro现在可以自由分发和修改。
- 在配备NVIDIA GPU的Windows环境下运行良好。Mac和Linux上的运行尚未验证。
- 请将您的请求留在 [![GitHub Issues](https://img.shields.io/github/issues/abus-aikorea/voice-pro)](https://github.com/abus-aikorea/voice-pro/issues)  或 [![GitHub Discussions](https://img.shields.io/github/discussions/abus-aikorea/voice-pro)](https://github.com/abus-aikorea/voice-pro/discussions)  页面。
- **故障排除**: 在大多数情况下，删除`installer_files`文件夹后重新运行`start.bat`即可解决问题（干净重装只需几分钟；`model/`中已下载的AI模型会被保留）。错误会以红色提示框(toast)的形式显示在WebUI中，并保持显示直到您手动关闭。



## 📰 新闻与历史

<details open>
<summary>version 4.2.1</summary>

- 🎤 VoxCPM2 只显示所选模式会用到的输入项（语音生成和配音工作室）：
  - **Voice Design** 会隐藏参考声音的输入项，风格栏变为必填的声音描述。
  - **Clone + Transcript** 会隐藏此模式不使用的风格栏。此前风格文字仍会被加上，可能影响语音。
  - 选择带有文本稿的示例声音时会切换到 **Clone + Transcript**（最接近参考声音）；清除参考音频后会切回 **Clone**。
  - CFG 和推理步数移到了折叠的 **高级设置** 中。
- ⬆️ 升级：`git pull` 后运行 **start.bat** 或 **update.bat**（Mac/Linux 为 `.sh`）。

</details>

<details>
<summary>version 4.2.0</summary>

- 🎤 新增 TTS 引擎 **VoxCPM2**（OpenBMB，Apache-2.0）：支持包括韩语在内的 30 种语言的零样本声音克隆，输出 48kHz。可在配音工作室和语音生成中使用，提供三种模式：**Clone**、**Clone + Transcript**（最接近参考声音）和 **Voice Design**（用文字描述声音，无需参考音频）。模型（约 5GB）在首次使用时下载。
- ⚡ 所有 TTS 引擎的配音速度都大幅提升：每行字幕现在在内存中处理，ffmpeg 只在生成最终文件时运行一次，而不是每行运行多次。在安全软件拖慢程序启动的电脑上效果最明显，此前这类电脑上的 Edge-TTS 配音变得非常慢。
- 🔁 Edge-TTS：服务中断的行会自动重试。仍然失败的行会带警告跳过，而不会中止整个配音；只有在服务本身不可用时，才会显示明确的提示并停止。
- 🛠️ 修复：在韩文 Windows 上，Demucs 人声分离不再在结束时因 `cp949`“codec can't decode”错误而失败。
- 📦 spaCy 语言模型（如 `en_core_web_lg`、`ko_core_news_lg`，每个数百 MB）现在只下载一次到 `model/spacy`，不再每次启动都重新下载。
- 🎙️ CosyVoice 将长行分段合成时会保留整句（此前只保留最后一段），kokoro 在各行之间复用其管线。
- ⬆️ F5-TTS 更新至 **1.2.0**，Azure Speech SDK 更新至 **1.53.1**。
- ⬆️ 升级：`git pull` 后运行 **start.bat** 或 **update.bat**（Mac/Linux 为 `.sh`）。新的软件包会自动安装。

</details>

<details>
<summary>version 4.1.1</summary>

- 🛠️ 修复：`start.bat` 不再因“installer_files is not writable by the current user”这个错误的提示而停止（v4.1.0 引入的问题）。
- 🌐 在公司网络等受限环境中安装更稳定：减少同时下载数、延长超时并增加重试次数，安装失败时会自动重试最多 3 次。已下载的软件包会保留，因此重新运行 `start.bat` 会接着安装，而不是从头开始。
- 📦 不再安装 `bitsandbytes`。它只在训练 F5-TTS 时需要，使用 Voice-Pro 并不需要，而且超过 55MB 的下载在公司网络中经常失败。
- 🌍 在被 Google 封锁的网络（429 / CAPTCHA，例如公司网络）上，免费翻译又能正常使用了：Voice-Pro 现在改用 translate.google.com 网页本身调用的端点，每次请求最多发送 50 行字幕，120 行字幕只需数秒。无需 API 密钥或额外设置；若该端点失败，会自动切换回原来的方式。
- 🌍 当 Google 封锁您的网络时，免费（Google）翻译不再逐行重试、最长等待近 30 分钟，而会在数十秒内停止并说明处理方式：稍后或换一个网络再试，或在 `.env` 中设置 Azure Translator（免费层：每月 200 万字符）。
- ⬆️ 更新：`git pull` 后运行 **start.bat** 或 **update.bat**（Mac/Linux 为 `.sh`）。若 v4.1.0 因“not writable”错误而停止，也无需删除 `installer_files`。

</details>

<details>
<summary>version 4.1</summary>

- 📥 **修复 YouTube 下载**：yt-dlp 更新至 **2026.12.6**，YouTube 现在需要的 JavaScript 运行环境（**Deno** + yt-dlp-ejs）会与其他软件包一起自动安装，无需额外设置。需要登录或年龄验证的视频，将 `cookies.txt`（Netscape 格式）放到 Voice-Pro 文件夹即可下载（现已支持所有操作系统）。
- 🎬 翻译语音比原视频长时，配音视频不再截掉结尾。
- ⏱️ 基于字幕的 TTS 在将字幕行往后移时，会保留每一行原本的时长（Edge、Azure、F5、CosyVoice、kokoro、RVC）。
- 🚨 Demucs 人声分离失败时，会直接显示真正的原因，而不是 ffmpeg 令人困惑的“No such file”错误。
- 📝 VTT 字幕改用标准的 `WEBVTT` 头部（提升与播放器及其他工具的兼容性）；含 BOM 或头部文字的文件也能正确读取。
- 🖥️ GPU 自动检测也会使用 `nvidia-smi`，修复同时具备集成 GPU 与 NVIDIA GPU 的笔记本被安装为 CPU 模式的问题；启动时会显示检测到的 GPU 与驱动版本。
- 🛠️ 安装程序：安装前先检查安装文件夹是否可写（若之前以管理员/sudo 安装，会提示解决方法），`configure.sh` 会安装 Linux 所需的构建工具（cmake、pkg-config、Python 头文件）。
- 🖥️ 更新至 Gradio **6.33** 与 edge-tts **7.4**；界面的 Noto Sans 字体现在能正确显示。
- ⬆️ 现有安装：获取新代码（`git pull` 或下载 Release）后，运行 **update.bat**（`update.sh`）。

</details>

<details>
<summary>version 4.0</summary>

- ⚡ **安装器从Miniconda/pip迁移到[uv](https://docs.astral.sh/uv/)** — 安装速度大幅提升，并可通过提交到仓库的`uv.lock`实现完全可复现的安装。所有内容都保存在`installer_files/`内（uv、Python、软件包）。
- 🐍 运行时升级：**Python 3.12、Torch 2.8.0+cu128（支持RTX 50系列）、Gradio 6.20**。
- 🎙️ 最新ASR套件：**faster-whisper 1.2.1**（large-v3-turbo、distil-large-v3.5）、openai-whisper 20250625、whisper-timestamped 1.15.9。whisperX已被移除（其依赖版本锁定阻碍了Gradio 6升级；现有配置会自动回退到faster-whisper）。
- 🗣️ 最新TTS套件：**F5-TTS 1.1.21**、kokoro 0.9.4、edge-tts 7.x，以及重新整合的**CosyVoice**（上游main分支）。
- 🇰🇷 新增可选TTS模型：**Fun-CosyVoice3-0.5B** — 支持包括韩语在内的9种语言，可在CosyVoice标签页中选择（首次使用时从官方HF仓库下载）。
- 🧹 **不再需要**CUDA Toolkit和Visual Studio Build Tools — 所有依赖都提供预编译wheel包，且PyTorch自带CUDA运行时。
- 🛡️ 对**受限/企业电脑**友好：无需管理员权限 — 如果未安装**ffmpeg**，`start.bat`会自动下载便携版；Whisper模型下载在传输中断/损坏后可自我修复；当网络对免费Google端点限流时，翻译会自动以退避方式重试（失败的行会被报告，并保留原文）。
- 🚨 **错误现在会显示在WebUI中**：每次失败都会显示红色错误提示框，并保持在屏幕上直到您手动关闭（此前是容易被忽略的10秒警告），并针对常见原因（缺少ffmpeg、未注册媒体等）提供可操作的提示信息。
- 🖥️ UI：迁移到**Gradio 6**（所有标签页采用全宽布局，字幕轨道直接显示在视频播放器中）。
- 🧽 `uninstall.bat`不再需要管理员权限，也不再强制重启；`uninstall.bat silent`可无人值守运行。

</details>

<details>
<summary>version 3.2</summary>

- 我们过去几个月一直专注于[WeConnect](https://www.wctokyoseoul.com)开发，完全无法管理Voice-Pro。 
- 我们决定开源所有Voice-Pro代码。
- Voice-Pro完全免费，支持Windows、Mac、Linux。
- [WeConnect](https://www.wctokyoseoul.com)是一个用于全球文化交流的应用程序。
- 与世界各地的 人们 连接，进行有意义的文化交流、语言学习和国际友谊。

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

- 🪄 支持 **F5-TTS** 的微调模型
- 🌍 支持的语言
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
<summary>版本 3.0</summary>

- 🔥 **AI Cover**功能已移除。  
- 🚀 添加了对**m-bain/whisperX**的支持。  

</details>

<details>
<summary>版本 2.0</summary>

- 🐍 使用Python 3.10.15、Torch 2.5.1+cu124和Gradio 5.14.0构建。  
- 🆓 免费试用支持最长**60秒**的媒体。  
- 🔥 添加了**AI Cover**功能。  
- 🎤 引入了对**CosyVoice**和**kokoro**的支持。  
- ⏳ 首次运行时下载**CozyVoice2-0.5B (9GB)**，根据网络速度可能需要超过1小时。  
- 🎧 用于语音克隆的语音样本将持续更新。  
- 📝 添加了**spaCy**以实现自然逐句翻译和TTS。  
- ☁️ 订阅版本包括**Microsoft Azure**的翻译和TTS。  
- 🏪 订阅版本在订阅期间提供**无限制使用**（无60秒限制），可通过  [![Shopify](https://img.shields.io/badge/Shopify-7ab55c.svg?style=flat-square&logo=shopify&logoColor=white)](https://r17wvy-t2.myshopify.com) 购买。  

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

## ⭐ 主要功能

### 1. 配音工作室
- YouTube视频下载与音频提取
- 使用**Demucs**进行声音分离
- 支持100多种语言的语音识别与翻译

### 2. 语音技术
- **语音转文本:** **Whisper**, **Faster-Whisper**, **Whisper-Timestamped**
- **文本转语音:** 
  - **Edge-TTS**: 100多种语言，400多种声音
  - **E2-TTS**, **F5-TTS**, **CosyVoice**, **VoxCPM2**: 零样本克隆
  - **kokoro**: 在HuggingFace TTS竞技场中排名第2

### 3. 实时翻译
- 即时语音识别
- 实时多语言翻译
- 可定制的音频输入



## 🤖 网页界面

### `配音工作室`标签页
- 集成中心：YouTube下载、降噪、字幕、翻译、TTS
- 支持所有ffmpeg兼容格式
- 输出选项：WAV、FLAC、MP3
- 支持100多种语言的字幕和识别
- 可调节TTS的速度、音量、音调
<p align="center"><img style="width: 90%; height: 90%" src="images/main_page.zh.jpg?raw=true" alt="多语言语音转换和字幕生成网页界面"/></p>

### `Whisper字幕`标签页
- 专用字幕：90多种语言
- 视频集成字幕显示
- 单词级高亮和降噪选项

### `翻译`标签页
- 100多种语言翻译
- 支持字幕文件（ASS、SSA、SRT等）
- 实时语音识别和翻译
<p align="center"><img style="width: 90%; height: 90%" src="images/live_translation_bbc.jpg?raw=true" alt="实时语音识别和翻译网页界面"/></p>

### `语音生成`标签页
- 选项：**Edge-TTS**、**F5-TTS**、**CosyVoice**、**VoxCPM2**、**kokoro**
- 使用名人声音制作播客和多语言支持
<p align="center"><img style="width: 90%; height: 90%" src="images/tts_f5_multi.jpg?raw=true" alt="使用语音克隆技术制作播客的网页界面"/></p>



## 🎤✨ 参考声音

- 请在Issues页面上请求想添加的声音。[Issues](https://github.com/abus-aikorea/voice-pro/issues/50)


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



## 💻 系统要求
- **操作系统：** Windows 10/11（64位）、Linux、Mac（Apple Silicon）
- **显卡：** 配备较新驱动的NVIDIA显卡（推荐驱动版本 >= 570；支持RTX 50系列）。无需安装CUDA Toolkit。
- **显存：** 4GB以上（推荐8GB以上）
- **内存：** 4GB以上
- **存储：** 20GB以上可用空间
- **网络：** 必需

## 📀 安装

使用**configure.bat**和**start.bat**轻松安装Voice-Pro（Mac/Linux上使用configure.sh和start.sh）。

### 1. 准备包
- 从[![GitHub Release](https://img.shields.io/github/v/release/abus-aikorea/voice-pro)](https://github.com/abus-aikorea/voice-pro/)下载最新发布版本（**Source code (zip)**）
```bash
git clone https://github.com/abus-aikorea/voice-pro.git
```

### 2. 安装和运行
1. 🚀 **configure.bat**（可选）
   - 在系统范围内安装git和ffmpeg（不再需要CUDA Toolkit / Visual Studio）
   - 需要管理员权限；只需运行一次
   - 没有管理员权限？可以跳过 — **start.bat**会自动下载便携版ffmpeg
2. 🚀 **start.bat**
   - 启动Voice-Pro网页界面
   - 首次运行时下载uv + Python 3.12，并根据锁定文件安装所有依赖（只需几分钟，而非数小时），然后下载AI模型（约10GB — 这才是耗时的部分）
   - GPU/CPU会自动检测；可通过`GPU_CHOICE`环境变量（`G`=NVIDIA、`C`=CPU）或删除`installer_files\gpu_choice.txt`来覆盖设置
   - 如果出现问题，删除**installer_files**后重试

### 3. 更新
- 🚀 **update.bat**：将Python环境精确地重新同步到仓库中提交的锁定文件（速度很快）

### 4. 卸载
- 运行**uninstall.bat**或删除文件夹（便携式安装）
- 无需管理员权限；添加`silent`参数可无人值守卸载（`uninstall.bat silent`）
- 只会删除`installer_files`文件夹 — 您的`model/`和`workspace/`文件夹会被保留


## 🔑 Azure服务（可选，.env）

默认情况下，Voice-Pro使用**免费**服务：翻译使用Deep-Translator（Google的免费Web端点），语音合成使用Edge-TTS。如果您拥有自己的**Microsoft Azure**订阅，可以将两者都切换到Azure API：

1. 在项目根目录将`.env.example`复制为`.env`：
   ```bash
   copy .env.example .env     # Windows
   cp .env.example .env       # Mac/Linux
   ```
2. 填写您的Azure凭据：
   ```ini
   # Azure Speech Service (TTS)
   AZURE_SPEECH_KEY=your_azure_speech_key_here
   AZURE_SPEECH_REGION=eastus

   # Azure Translator Service
   AZURE_TRANSLATOR_KEY=your_azure_translator_key_here
   AZURE_TRANSLATOR_ENDPOINT=https://your-translator-resource.cognitiveservices.azure.com/
   AZURE_TRANSLATOR_REGION=eastus
   ```
3. 重启Voice-Pro。启动时会自动检测有效的密钥 — 翻译将切换到**Azure Translator**，语音生成的第一个标签页将变为**Azure-TTS**。

**什么情况下值得配置？**
- 🏢 **企业/受限网络**：安全设备经常对免费的`translate.google.com`端点进行限流或屏蔽，导致较长的字幕翻译变慢或失败。Voice-Pro会以退避方式重试，并为失败的行保留原文（您会看到带有失败数量的警告），但使用Azure Translator可以完全避免这个问题。
- 🗣️ 更高质量、更稳定的TTS语音，以及更高的速率限制。
- 请**不要**将`.env`提交到版本控制 — 它包含您的私人密钥。


## ❓使用技巧

#### 浏览器没有自动启动时
- 关闭Windows命令窗口，重新运行start.bat，或
- 直接启动浏览器，在地址栏输入Windows命令窗口显示的地址（例如**http://127.0.0.1:7870**）

#### 出现CUDA内存不足错误时
- 在Windows任务管理器-性能标签中检查GPU内存状态
- 将降噪级别设置为0或1。降噪级别2需要8GB以上的GPU内存
- 将计算类型设置为int类型。float类型质量更好但需要更多GPU内存

#### 如何提高字幕质量？
- 字幕质量通常随着使用更大的Whisper模型而提高，但并不总是如此。large > medium > small > base > tiny
- 在计算类型中，float类型性能更好。int类型通过模型量化降低GPU使用量并提高速度，但性能较差
- 提高降噪级别可以更多地去除背景音，只将剩余的语音用于语音识别。但不总是能保证更好的结果

#### YouTube 下载失败时
- YouTube 经常变动。请获取最新代码（`git pull`）后运行 **update.bat**（`update.sh`），安装最新的 yt-dlp。
- 需要登录或年龄验证的视频，请从浏览器将 YouTube Cookie 导出为 `cookies.txt`（Netscape 格式），放到 Voice-Pro 文件夹（`start.bat` 所在的文件夹）。


## 🚨 通知
- 所有Voice-Pro代码已公开。现在完全免费使用。
- [WeConnect](https://www.wctokyoseoul.com)是一个面向全球文化交流的通信平台。




<br />

## ⏳ 用于字幕制作、翻译和TTS的SaaS平台

下表列出了支持字幕制作、翻译和文本转语音（TTS/配音）功能的SaaS平台。成本基于2025年4月15日的最新定价数据，计算包括处理60分钟韩语视频的字幕生成、英语翻译和英语配音。

| 平台 | 字幕制作 | 翻译 | TTS/配音 | 60分钟视频处理成本 (美元, 约) | 主要功能 |
| --- | --- | --- | --- | --- | --- |
| **[Maestra](https://maestra.ai)** | ✅ | ✅ | ✅ | $23.70 | 支持125+语言，实时字幕，SEO关键词提取，15分钟免费试用。 |
| **[Kapwing](https://www.kapwing.com)** | ✅ | ✅ | ✅ | $30\~$40 (Pro计划，按分钟) | AI字幕，100+语言翻译，自动唇同步配音，提供免费层。 |
| **[VEED.IO](https://www.veed.io)** | ✅ | ✅ | ❌ | $24\~$36 (Pro计划，部分处理) | 99.9%准确字幕，Instagram优化字幕，直观编辑器。 |
| **[HappyScribe](https://happyscribe.com)** | ✅ | ✅ | ✅ | $36\~$48 (按需付费) | 120+语言，专业校对选项，安全，会议转录。 |
| **[Sonix](https://sonix.ai)** | ✅ | ✅ | ✅ | $30\~$40 (Standard计划) | 54+语言，30分钟免费转录，YouTube/Zoom集成。 |
| **[Descript](https://descript.com)** | ✅ | ✅ | ✅ | $36\~$48 (Creator计划) | 文本编辑，Overdub TTS，填充词移除，1小时免费转录。 |
| **[AppTek](https://apptek.ai)** | ✅ | ✅ | ✅ | 定制定价 (联系) | 媒体专用，定制模型，元数据生成，基于云的Workbench。 |
| **[Transkriptor](https://transkriptor.com)** | ✅ | ✅ | ❌ | $12\~$18 (按需付费) | 100+语言，YouTube链接转录，99%准确度，简单编辑器。 |

### 成本计算详情

- **[Maestra](https://maestra.ai)**: Premium计划 ($158/月，1200积分)。60分钟视频：字幕60积分 + 翻译60积分 + 配音60积分 = 180积分。成本 = (180/1200) \* $158 = $23.70。
- **[Kapwing](https://www.kapwing.com)**: Pro计划 (\~$24/月，分钟限制)。字幕+翻译+配音每分钟$0.50\~$0.67估算（基于分钟定价趋势）。60分钟成本：$30\~$40。需确认准确价格。
- **[VEED.IO](https://www.veed.io)**: Pro计划 (\~$24/月)。字幕+翻译每分钟$0.40\~$0.60估算。无TTS，部分处理。60分钟成本：$24\~$36。请在veed.io确认。
- **[HappyScribe](https://happyscribe.com)**: 按需付费 (转录每分钟\~$0.20，翻译$0.20，配音$0.20)。60分钟成本：$36\~$48（假设组合服务）。请在happyscribe.com确认。
- **[Sonix](https://sonix.ai)**: Standard计划 (转录每小时\~$10，翻译/配音额外)。总计每分钟$0.50\~$0.67估算。60分钟成本：$30\~$40。请在sonix.ai确认。
- **[Descript](https://descript.com)**: Creator计划 (\~$24/月，时间限制)。字幕+翻译+配音每分钟$0.60\~$0.80估算。60分钟成本：$36\~$48。请在descript.com确认。
- **[AppTek](https://apptek.ai)**: 企业定制定价。无公开分钟费率。请联系apptek.ai获取报价。
- **[Transkriptor](https://transkriptor.com)**: 按需付费 (转录每分钟$0.05\~$0.10，翻译类似)。无TTS，部分处理。60分钟成本：$12\~$18。请在transkriptor.com确认。

### 备注

- **60分钟视频处理成本**: 成本为处理60分钟韩语视频的字幕、英语翻译和英语配音（若可用）的近似值。无TTS的平台（例：VEED.IO、Transkriptor）反映部分处理成本。
- **语言支持**: 大多数平台支持韩语和英语。具体语言支持请在各网站确认。
- **使用场景**:
  - 媒体/娱乐: AppTek, Maestra
  - 社交媒体: Kapwing, VEED.IO
  - 播客/访谈: Sonix, Descript
  - 在线学习/全球内容: Transkriptor, HappyScribe
- **价格更新**: 因计划变更或促销，价格可能有所变动。请在官方网站查看最新信息。
- 如需贡献或推荐特定使用场景，请在此仓库中提交问题或拉取请求！

<br />


## ☕ 贡献

您好，我是Voice-Pro团队的戴维。
我们的团队致力于发掘业内顶尖的人工智能技术，并提供给所有人，让大家都能轻松便捷地使用。
我们是一家刚成立一年的韩国小型创业公司。我们努力工作，旨在帮助您和其他创作者制作出色的内容。

您的⭐⭐⭐⭐⭐评价对我们的业务与您共同成长至关重要，我们对此深表感谢。请您支持我们这个小团队。

谢谢，
ABUS客户服务

- 如果您想参与并帮助我们进行此项目，请随时创建一个 [Issues](https://github.com/abus-aikorea/voice-pro/issues)。
- 如果出现问题，请提交一个 [Pull requests](https://github.com/abus-aikorea/voice-pro/pulls) 以改进此项目。
- 欢迎任何类型的贡献。
- 有关购买、商业伙伴关系、技术调整、投资和其他相关事宜的咨询，请通过电子邮件 (<abus.aikorea@gmail.com>) 与我们联系。
- 如果您喜欢这个项目，请给这个存储库加星标。我们将非常感谢。 ⭐⭐⭐
- 您可以在这里通过捐赠支持 Voice-Pro：    
</a>
  <a href="https://www.buymeacoffee.com/abus">
  <img src="https://www.buymeacoffee.com/assets/img/custom_images/orange_img.png" alt="Buy Me a Coffee" style="height: 20px;">
</a>




## 📬 联系方式
- Email: <abus.aikorea@gmail.com>
- Homepage (Korean): <https://www.wctokyoseoul.com>



## 🙏 鸣谢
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

## ©️ 版权信息
  <img src="images/ABUS-logo.jpg" width="100" height="100"> by [ABUS](https://www.wctokyoseoul.com)   