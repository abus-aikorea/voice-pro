<!--
    title: Voice-Pro：終極AI語音轉換和多語言翻譯工具
    description: 強大的AI驅動Web應用程式，用於YouTube影片處理、語音識別、翻譯和多語言支援的文字到語音轉換
    keywords: AI語音轉換, YouTube翻譯, 字幕生成, 語音轉文字, 文字轉語音, 語音克隆, 多語言翻譯, ElevenLabs替代品
    author: ABUS
    version: 4.2.1
    last-updated: 2026-12-10
    product-type: AI多媒體處理軟體
    platforms: Windows
    technology-stack: Whisper, Edge-TTS, Gradio, CUDA, Faster-Whisper, Whisper-Timestamped, E2-TTS, F5-TTS, YouTube Downloader, Demucs, MDX-Net, CosyVoice, VoxCPM2, kokoro, uv
    license: LGPL
-->

<h1 align="center">
Voice-Pro
</h1>

<p align="center">
  <i align="center">最佳AI語音識別、翻譯和多語言配音解決方案 🚀</i>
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
    <img src="images/main_page_crop.tw.jpg?raw=true" alt="Dubbing Studio"/>
</p>
<br />


## 🎙️ 為語音識別、翻譯和配音設計的AI驅動網絡應用程序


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

Voice-Pro是一款革新多媒體內容製作的先進網頁應用程式。它將YouTube影片下載、音訊分離、語音辨識、翻譯和文字轉語音(TTS)整合到一個強大的工具中，為創作者、研究人員和多語言專家提供理想的解決方案。

- 🔊 頂級語音識別: **Whisper**, **Faster-Whisper**, **Whisper-Timestamped**
- 🎤 零樣本語音複製: **F5-TTS**, **E2-TTS**, **CosyVoice**（包含 **Fun-CosyVoice3** — 支援韓語及其他8種語言）、**VoxCPM2**（支援包含韓語在內的 30 種語言，並可僅憑文字描述生成聲音的 Voice Design）
- 📢 多語言文本轉語音: **Edge-TTS**, **kokoro**（可使用您自己的金鑰啟用 **Azure TTS** — 請參閱下方「Azure 服務」章節）
- 🎥 YouTube處理與音頻提取: **yt-dlp**
- 🌍 超過100種語言的即時翻譯: **Deep-Translator**（可使用您自己的金鑰啟用 **Azure Translator**）


作為**ElevenLabs**的強大替代方案，Voice-Pro為播客主持人、開發者和創作者提供進階語音解決方案。

## ⚠️ 請注意
- 由於[WeConnect](https://www.wctokyoseoul.com)開發工作，Voice-Pro的開發和更新暫時無法進行。
- 我們已經公開了所有Voice-Pro代碼並完全免費。Voice-Pro現在可以自由分發和修改。
- 在配備NVIDIA GPU的Windows環境下運行良好。Mac和Linux上的運行尚未驗證。
- 請將您的請求留在 [![GitHub Issues](https://img.shields.io/github/issues/abus-aikorea/voice-pro)](https://github.com/abus-aikorea/voice-pro/issues)  或 [![GitHub Discussions](https://img.shields.io/github/discussions/abus-aikorea/voice-pro)](https://github.com/abus-aikorea/voice-pro/discussions)  頁面。
- **故障排除**: 在大多數情況下，刪除`installer_files`資料夾後重新運行`start.bat`即可解決問題（全新重新安裝只需幾分鐘；已下載到`model/`的AI模型會保留）。錯誤會在WebUI中以紅色提示框顯示，並保持到您關閉為止。



## 📰 新聞與歷史

<details open>
<summary>version 4.2.1</summary>

- 🎤 VoxCPM2 只顯示所選模式會用到的輸入項（語音生成和配音工作室）：
  - **Voice Design** 會隱藏參考聲音的輸入項，風格欄變為必填的聲音描述。
  - **Clone + Transcript** 會隱藏此模式不使用的風格欄。先前風格文字仍會被加上，可能影響語音。
  - 選擇帶有文字稿的範例聲音時會切換到 **Clone + Transcript**（最接近參考聲音）；清除參考音訊後會切回 **Clone**。
  - CFG 和推理步數移到了摺疊的 **進階設定** 中。
- ⬆️ 升級：`git pull` 後執行 **start.bat** 或 **update.bat**（Mac/Linux 為 `.sh`）。

</details>

<details>
<summary>version 4.2.0</summary>

- 🎤 新增 TTS 引擎 **VoxCPM2**（OpenBMB，Apache-2.0）：支援包括韓語在內的 30 種語言的零樣本聲音複製，輸出 48kHz。可在配音工作室和語音生成中使用，提供三種模式：**Clone**、**Clone + Transcript**（最接近參考聲音）和 **Voice Design**（用文字描述聲音，無需參考音訊）。模型（約 5GB）在首次使用時下載。
- ⚡ 所有 TTS 引擎的配音速度都大幅提升：每行字幕現在在記憶體中處理，ffmpeg 只在產生最終檔案時執行一次，而不是每行執行多次。在安全軟體拖慢程式啟動的電腦上效果最明顯，先前這類電腦上的 Edge-TTS 配音變得非常慢。
- 🔁 Edge-TTS：服務中斷的行會自動重試。仍然失敗的行會帶警告略過，而不會中止整個配音；只有在服務本身無法使用時，才會顯示明確的提示並停止。
- 🛠️ 修正：在韓文 Windows 上，Demucs 人聲分離不再於結束時因 `cp949`「codec can't decode」錯誤而失敗。
- 📦 spaCy 語言模型（如 `en_core_web_lg`、`ko_core_news_lg`，每個數百 MB）現在只下載一次到 `model/spacy`，不再每次啟動都重新下載。
- 🎙️ CosyVoice 將長行分段合成時會保留整句（先前只保留最後一段），kokoro 在各行之間重複使用其管線。
- ⬆️ F5-TTS 更新至 **1.2.0**，Azure Speech SDK 更新至 **1.53.1**。
- ⬆️ 升級：`git pull` 後執行 **start.bat** 或 **update.bat**（Mac/Linux 為 `.sh`）。新的套件會自動安裝。

</details>

<details>
<summary>version 4.1.1</summary>

- 🛠️ 修正：`start.bat` 不再因「installer_files is not writable by the current user」這個錯誤的訊息而停止（v4.1.0 產生的錯誤）。
- 🌐 在公司網路等受限環境中安裝更穩定：減少同時下載數、延長逾時並增加重試次數，安裝失敗時會自動重試最多 3 次。已下載的套件會保留，因此重新執行 `start.bat` 會接續安裝，而不是從頭開始。
- 📦 不再安裝 `bitsandbytes`。它只在訓練 F5-TTS 時需要，使用 Voice-Pro 並不需要，而且超過 55MB 的下載在公司網路中經常失敗。
- 🌍 在被 Google 封鎖的網路（429 / CAPTCHA，例如公司網路）上，免費翻譯又能正常使用了：Voice-Pro 現在改用 translate.google.com 網頁本身呼叫的端點，每次請求最多送出 50 行字幕，120 行字幕只需數秒。不需要 API 金鑰或額外設定；若此端點失敗，會自動改回原本的方式。
- 🌍 當 Google 封鎖您的網路時，免費（Google）翻譯不再逐行重試、最長等待近 30 分鐘，而會在數十秒內停止並說明處理方式：稍後或換一個網路再試，或在 `.env` 中設定 Azure Translator（免費層：每月 200 萬字元）。
- ⬆️ 更新：`git pull` 後執行 **start.bat** 或 **update.bat**（Mac/Linux 為 `.sh`）。若 v4.1.0 因「not writable」錯誤而停止，也不需要刪除 `installer_files`。

</details>

<details>
<summary>version 4.1</summary>

- 📥 **修復 YouTube 下載**：yt-dlp 更新至 **2026.12.6**，YouTube 現在需要的 JavaScript 執行環境（**Deno** + yt-dlp-ejs）會與其他套件一起自動安裝，無需額外設定。需要登入或年齡驗證的影片，將 `cookies.txt`（Netscape 格式）放到 Voice-Pro 資料夾即可下載（現已支援所有作業系統）。
- 🎬 翻譯語音比原影片長時，配音影片不再截掉結尾。
- ⏱️ 基於字幕的 TTS 在將字幕行往後移時，會保留每一行原本的長度（Edge、Azure、F5、CosyVoice、kokoro、RVC）。
- 🚨 Demucs 人聲分離失敗時，會直接顯示真正的原因，而不是 ffmpeg 令人困惑的「No such file」錯誤。
- 📝 VTT 字幕改用標準的 `WEBVTT` 標頭（提升與播放器及其他工具的相容性）；含 BOM 或標頭文字的檔案也能正確讀取。
- 🖥️ GPU 自動偵測也會使用 `nvidia-smi`，修正同時具備內建 GPU 與 NVIDIA GPU 的筆電被安裝成 CPU 模式的問題；啟動時會顯示偵測到的 GPU 與驅動程式版本。
- 🛠️ 安裝程式：安裝前先確認安裝資料夾是否可寫入（若先前以系統管理員/sudo 安裝，會提示解決方法），`configure.sh` 會安裝 Linux 所需的建置工具（cmake、pkg-config、Python 標頭檔）。
- 🖥️ 更新至 Gradio **6.33** 與 edge-tts **7.4**；介面的 Noto Sans 字型現在能正確顯示。
- ⬆️ 既有安裝：取得新程式碼（`git pull` 或下載 Release）後，執行 **update.bat**（`update.sh`）。

</details>

<details>
<summary>version 4.0</summary>

- ⚡ **安裝程式從Miniconda/pip遷移至[uv](https://docs.astral.sh/uv/)** — 安裝速度大幅提升，並可從已提交的`uv.lock`完全重現安裝。所有內容都保留在`installer_files/`內（uv、Python、套件）。
- 🐍 升級執行環境：**Python 3.12、Torch 2.8.0+cu128（支援RTX 50系列）、Gradio 6.20**。
- 🎙️ 最新ASR堆疊：**faster-whisper 1.2.1**（large-v3-turbo、distil-large-v3.5）、openai-whisper 20250625、whisper-timestamped 1.15.9。whisperX已被移除（其相依套件的版本鎖定阻礙了Gradio 6升級；既有設定會自動改用faster-whisper）。
- 🗣️ 最新TTS堆疊：**F5-TTS 1.1.21**、kokoro 0.9.4、edge-tts 7.x，並重新整合了上游main版本的**CosyVoice**。
- 🇰🇷 新增可選TTS模型：**Fun-CosyVoice3-0.5B** — 支援包含韓語在內的9種語言，可在CosyVoice標籤頁中選擇（首次使用時會從官方HF儲存庫下載）。
- 🧹 **不再需要**CUDA Toolkit和Visual Studio Build Tools — 所有相依套件均提供預先建置的wheel，且PyTorch內建CUDA執行階段。
- 🛡️ 對**受限/公司電腦**友善：無需管理員權限 — 若未安裝**ffmpeg**，`start.bat`會自動下載可攜式版本；Whisper模型下載在傳輸中斷/損毀後可自我修復；當網路對免費的Google端點進行速率限制時，翻譯會自動以退避方式重試（失敗的行會被回報，並保留原文）。
- 🚨 **錯誤現在會顯示在WebUI中**：每個失敗都會顯示紅色錯誤提示框，並保持在畫面上直到您關閉為止（以前是容易錯過的10秒警告），並針對常見原因（缺少ffmpeg、未登錄媒體等）提供可操作的訊息。
- 🖥️ UI：遷移至**Gradio 6**（所有標籤頁採用全寬版面配置，字幕軌道直接顯示在影片播放器中）。
- 🧽 `uninstall.bat`不再需要管理員權限，也不再強制重新開機；`uninstall.bat silent`可無人值守執行。

</details>

<details>
<summary>version 3.2</summary>

- 我們過去幾個月一直專注於[WeConnect](https://www.wctokyoseoul.com)開發，完全無法管理Voice-Pro。 
- 我們決定開源所有Voice-Pro代碼。
- Voice-Pro完全免費，支援Windows、Mac、Linux。
- [WeConnect](https://www.wctokyoseoul.com)是一個用於全球文化交流的應用程式。
- 與世界各地的 人們 連接，進行有意義的文化交流、語言學習和國際友誼。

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

- 🪄 支援 **F5-TTS** 的微調模型
- 🌍 支援的語言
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
- 🚀 添加了對**m-bain/whisperX**的支持。  

</details>

<details>
<summary>版本 2.0</summary>

- 🐍 使用Python 3.10.15、Torch 2.5.1+cu124和Gradio 5.14.0構建。  
- 🆓 免費試用支持最長**60秒**的媒體。  
- 🔥 添加了**AI Cover**功能。  
- 🎤 引入了對**CosyVoice**和**kokoro**的支持。  
- ⏳ 首次運行時下載**CozyVoice2-0.5B (9GB)**，根據網絡速度可能需要超過1小時。  
- 🎧 用於語音克隆的語音樣本將持續更新。  
- 📝 添加了**spaCy**以實現自然逐句翻譯和TTS。  
- ☁️ 訂閱版本包括**Microsoft Azure**的翻譯和TTS。  
- 🏪 訂閱版本在訂閱期間提供**無限制使用**（無60秒限制），可通過[![Shopify](https://img.shields.io/badge/Shopify-7ab55c.svg?style=flat-square&logo=shopify&logoColor=white)](https://r17wvy-t2.myshopify.com)購買。  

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
- YouTube視頻下載與音頻提取
- 使用**Demucs**進行聲音分離
- 支持100多種語言的語音識別與翻譯

### 2. 語音技術
- **語音轉文本:** **Whisper**, **Faster-Whisper**, **Whisper-Timestamped**
- **文本轉語音:** 
  - **Edge-TTS**: 100多種語言，400多種聲音
  - **E2-TTS**, **F5-TTS**, **CosyVoice**, **VoxCPM2**: 零樣本克隆
  - **kokoro**: 在HuggingFace TTS競技場中排名第2

### 3. 實時翻譯
- 即時語音識別
- 實時多語言翻譯
- 可自定義的音頻輸入



## 🤖 網頁介面

### `配音工作室`標籤頁
- 整合中心：YouTube下載、降噪、字幕、翻譯、TTS
- 支援所有ffmpeg相容格式
- 輸出選項：WAV、FLAC、MP3
- 支援100多種語言的字幕和辨識
- 可調節TTS的速度、音量、音調
<p align="center"><img style="width: 90%; height: 90%" src="images/main_page.tw.jpg?raw=true" alt="多語言語音轉換和字幕生成網頁介面"/></p>

### `Whisper字幕`標籤頁
- 專用字幕：90多種語言
- 影片整合字幕顯示
- 單字級醒目提示和降噪選項

### `翻譯`標籤頁
- 100多種語言翻譯
- 支援字幕檔案（ASS、SSA、SRT等）
- 即時語音辨識和翻譯
<p align="center"><img style="width: 90%; height: 90%" src="images/live_translation_bbc.jpg?raw=true" alt="即時語音辨識和翻譯網頁介面"/></p>

### `語音生成`標籤頁
- 選項：**Edge-TTS**、**F5-TTS**、**CosyVoice**、**VoxCPM2**、**kokoro**
- 使用名人聲音製作播客和多語言支援
<p align="center"><img style="width: 90%; height: 90%" src="images/tts_f5_multi.jpg?raw=true" alt="使用語音克隆技術製作播客的網頁介面"/></p>


## 🎤✨ 參考聲音

- 請在Issues頁面上請求想添加的聲音。[Issues](https://github.com/abus-aikorea/voice-pro/issues/50)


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



## 💻 系統需求
- **作業系統：** Windows 10/11（64位元）、Linux、Mac（Apple Silicon）
- **顯示卡：** 配備較新驅動程式的NVIDIA顯示卡（建議570以上；支援RTX 50系列）。無需安裝CUDA Toolkit。
- **顯示記憶體：** 4GB以上（建議8GB以上）
- **記憶體：** 4GB以上
- **儲存空間：** 20GB以上可用空間
- **網路：** 必需

## 📀 安裝

使用**configure.bat**和**start.bat**輕鬆安裝Voice-Pro（Mac/Linux上使用configure.sh和start.sh）。

### 1. 準備套件
- 從[![GitHub Release](https://img.shields.io/github/v/release/abus-aikorea/voice-pro)](https://github.com/abus-aikorea/voice-pro/)下載最新發布版本（**Source code (zip)**）
```bash
git clone https://github.com/abus-aikorea/voice-pro.git
```

### 2. 安裝和執行
1. 🚀 **configure.bat**（可選）
   - 在系統範圍內安裝git和ffmpeg（不再需要CUDA Toolkit / Visual Studio）
   - 需要管理員權限；只需執行一次
   - 沒有管理員權限？可以跳過 — **start.bat**會自動下載可攜式ffmpeg
2. 🚀 **start.bat**
   - 啟動Voice-Pro網頁介面
   - 首次執行時會下載uv + Python 3.12，並從lockfile安裝所有相依套件（只需幾分鐘，而非數小時），然後下載AI模型（約10GB — 這是最耗時的部分）
   - 自動偵測GPU/CPU；可透過`GPU_CHOICE`環境變數（`G`=NVIDIA，`C`=CPU）或刪除`installer_files\gpu_choice.txt`來覆寫
   - 如果出現問題，刪除**installer_files**後重試

### 3. 更新
- 🚀 **update.bat**：將Python環境精確地重新同步至已提交的lockfile（快速）

### 4. 解除安裝
- 執行**uninstall.bat**或刪除資料夾（可攜式安裝）
- 無需管理員權限；加上`silent`即可無人值守移除（`uninstall.bat silent`）
- 只會移除`installer_files`資料夾 — 您的`model/`和`workspace/`資料夾會保留

## 🔑 Azure服務（可選，.env）

Voice-Pro預設使用**免費**服務：翻譯使用Deep-Translator（Google的免費網頁端點），語音合成使用Edge-TTS。如果您擁有自己的**Microsoft Azure**訂閱，可以將兩者都切換至Azure API：

1. 將專案根目錄中的`.env.example`複製為`.env`：
   ```bash
   copy .env.example .env     # Windows
   cp .env.example .env       # Mac/Linux
   ```
2. 填入您的Azure憑證：
   ```ini
   # Azure Speech Service (TTS)
   AZURE_SPEECH_KEY=your_azure_speech_key_here
   AZURE_SPEECH_REGION=eastus

   # Azure Translator Service
   AZURE_TRANSLATOR_KEY=your_azure_translator_key_here
   AZURE_TRANSLATOR_ENDPOINT=https://your-translator-resource.cognitiveservices.azure.com/
   AZURE_TRANSLATOR_REGION=eastus
   ```
3. 重新啟動Voice-Pro。啟動時會自動偵測有效的金鑰 — 翻譯會切換至**Azure Translator**，語音生成的第一個標籤頁會變為**Azure-TTS**。

**什麼情況下值得設定？**
- 🏢 **公司/受限網路**：資安設備經常對免費的`translate.google.com`端點進行速率限制或封鎖，導致長字幕翻譯變慢或失敗。Voice-Pro會以退避方式重試，並保留失敗行的原文（您會看到帶有失敗數量的警告），但使用Azure Translator可以完全避免這個問題。
- 🗣️ 更高品質、更一致的TTS聲音，以及更高的速率限制。
- **切勿**將`.env`提交至版本控制 — 其中包含您的私人金鑰。

## ❓使用技巧

#### 瀏覽器沒有自動啟動時
- 關閉Windows命令視窗，重新執行start.bat，或
- 直接啟動瀏覽器，在網址列輸入Windows命令視窗顯示的網址（例如**http://127.0.0.1:7870**）

#### 出現CUDA記憶體不足錯誤時
- 在Windows工作管理員-效能標籤中檢查GPU記憶體狀態
- 將降噪等級設定為0或1。降噪等級2需要8GB以上的GPU記憶體
- 將計算類型設定為int類型。float類型品質更好但需要更多GPU記憶體

#### 如何提高字幕品質？
- 字幕品質通常隨著使用更大的Whisper模型而提高，但並不總是如此。large > medium > small > base > tiny
- 在計算類型中，float類型效能更好。int類型透過模型量化降低GPU使用量並提高速度，但效能較差
- 提高降噪等級可以更多地去除背景音，只將剩餘的語音用於語音辨識。但不總是能保證更好的結果

#### YouTube 下載失敗時
- YouTube 經常變動。請取得最新程式碼（`git pull`）後執行 **update.bat**（`update.sh`），安裝最新的 yt-dlp。
- 需要登入或年齡驗證的影片，請從瀏覽器將 YouTube Cookie 匯出為 `cookies.txt`（Netscape 格式），放到 Voice-Pro 資料夾（`start.bat` 所在的資料夾）。


## 🚨 通知
- 所有Voice-Pro代碼已公開。現在完全免費使用。
- [WeConnect](https://www.wctokyoseoul.com)是一個面向全球文化交流的通信平台。



<br />

## ⏳ 用於字幕製作、翻譯和TTS的SaaS平台

下表列出了支援字幕製作、翻譯和文字轉語音（TTS/配音）功能的SaaS平台。成本基於2025年4月15日的最新定價數據，計算包括處理60分鐘韓語影片的字幕生成、英語翻譯和英語配音。

| 平台 | 字幕製作 | 翻譯 | TTS/配音 | 60分鐘影片處理成本 (美元, 約) | 主要功能 |
| --- | --- | --- | --- | --- | --- |
| **[Maestra](https://maestra.ai)** | ✅ | ✅ | ✅ | $23.70 | 支援125+語言，實時字幕，SEO關鍵詞提取，15分鐘免費試用。 |
| **[Kapwing](https://www.kapwing.com)** | ✅ | ✅ | ✅ | $30\~$40 (Pro計劃，按分鐘) | AI字幕，100+語言翻譯，自動唇部同步配音，提供免費層。 |
| **[VEED.IO](https://www.veed.io)** | ✅ | ✅ | ❌ | $24\~$36 (Pro計劃，部分處理) | 99.9%精準字幕，Instagram優化字幕，直觀編輯器。 |
| **[HappyScribe](https://happyscribe.com)** | ✅ | ✅ | ✅ | $36\~$48 (按需付費) | 120+語言，專業校對選項，安全，會議轉錄。 |
| **[Sonix](https://sonix.ai)** | ✅ | ✅ | ✅ | $30\~$40 (Standard計劃) | 54+語言，30分鐘免費轉錄，YouTube/Zoom整合。 |
| **[Descript](https://descript.com)** | ✅ | ✅ | ✅ | $36\~$48 (Creator計劃) | 文字編輯，Overdub TTS，填充詞移除，1小時免費轉錄。 |
| **[AppTek](https://apptek.ai)** | ✅ | ✅ | ✅ | 客製化定價 (聯繫) | 媒體專用，客製化模型，元數據生成，基於雲的Workbench。 |
| **[Transkriptor](https://transkriptor.com)** | ✅ | ✅ | ❌ | $12\~$18 (按需付費) | 100+語言，YouTube連結轉錄，99%精準度，簡單編輯器。 |

### 成本計算詳情

- **[Maestra](https://maestra.ai)**: Premium計劃 ($158/月，1200積分)。60分鐘影片：字幕60積分 + 翻譯60積分 + 配音60積分 = 180積分。成本 = (180/1200) \* $158 = $23.70。
- **[Kapwing](https://www.kapwing.com)**: Pro計劃 (\~$24/月，分鐘限制)。字幕+翻譯+配音每分鐘$0.50\~$0.67估算（基於分鐘定價趨勢）。60分鐘成本：$30\~$40。需確認準確價格。
- **[VEED.IO](https://www.veed.io)**: Pro計劃 (\~$24/月)。字幕+翻譯每分鐘$0.40\~$0.60估算。無TTS，部分處理。60分鐘成本：$24\~$36。請在veed.io確認。
- **[HappyScribe](https://happyscribe.com)**: 按需付費 (轉錄每分鐘\~$0.20，翻譯$0.20，配音$0.20)。60分鐘成本：$36\~$48（假設組合服務）。請在happyscribe.com確認。
- **[Sonix](https://sonix.ai)**: Standard計劃 (轉錄每小時\~$10，翻譯/配音額外)。總計每分鐘$0.50\~$0.67估算。60分鐘成本：$30\~$40。請在sonix.ai確認。
- **[Descript](https://descript.com)**: Creator計劃 (\~$24/月，時間限制)。字幕+翻譯+配音每分鐘$0.60\~$0.80估算。60分鐘成本：$36\~$48。請在descript.com確認。
- **[AppTek](https://apptek.ai)**: 企業客製化定價。無公開分鐘費率。請聯繫apptek.ai獲取報價。
- **[Transkriptor](https://transkriptor.com)**: 按需付費 (轉錄每分鐘$0.05\~$0.10，翻譯類似)。無TTS，部分處理。60分鐘成本：$12\~$18。請在transkriptor.com確認。

### 備註

- **60分鐘影片處理成本**: 成本為處理60分鐘韓語影片的字幕、英語翻譯和英語配音（若可用）的近似值。無TTS的平台（例：VEED.IO、Transkriptor）反映部分處理成本。
- **語言支援**: 大多數平台支援韓語和英語。具體語言支援請在各網站確認。
- **使用場景**:
  - 媒體/娛樂: AppTek, Maestra
  - 社交媒體: Kapwing, VEED.IO
  - 播客/訪談: Sonix, Descript
  - 在線學習/全球內容: Transkriptor, HappyScribe
- **價格更新**: 因計劃變更或促銷，價格可能有所變動。請在官方網站查看最新信息。
- 如需貢獻或推薦特定使用場景，請在此倉庫中提交問題或拉取請求！

<br />



## ☕ 貢獻

您好，我是Voice-Pro團隊的戴維。
我們的團隊致力於發掘業內頂尖的人工智慧技術，並提供給大家，讓大家都能輕鬆便捷地使用。
我們是一家剛成立一年的韓國小型創業公司。我們努力工作，旨在幫助您和其他創作者製作出色的內容。

您的⭐⭐⭐⭐⭐評價對我們的業務與您共同成長至關重要，我們對此深表感謝。請您支持我們這個小團隊。

謝謝，
ABUS客戶服務


- 如果您想參與並幫助我們進行此專案，請隨時建立一個 [Issues](https://github.com/abus-aikorea/voice-pro/issues)。
- 如果出現問題，請提交一個 [Pull requests](https://github.com/abus-aikorea/voice-pro/pulls) 以改進此專案。
- 歡迎任何類型的貢獻。
- 有關購買、商業夥伴關係、技術調整、投資和其他相關事宜的諮詢，請透過電子郵件 (<abus.aikorea@gmail.com>) 與我們聯繫。
- 如果您喜歡這個專案，請給這個儲存庫加星號。我們將非常感謝。 ⭐⭐⭐
- 您可以在這裡透過捐贈支持 Voice-Pro：    
</a>
  <a href="https://www.buymeacoffee.com/abus">
  <img src="https://www.buymeacoffee.com/assets/img/custom_images/orange_img.png" alt="Buy Me a Coffee" style="height: 20px;">
</a>


## 📬 聯絡方式
- Email: <abus.aikorea@gmail.com>
- Homepage (Korean): <https://www.wctokyoseoul.com>



## 🙏 鳴謝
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

## ©️ 版權資訊
  <img src="images/ABUS-logo.jpg" width="100" height="100"> by [ABUS](https://www.wctokyoseoul.com)