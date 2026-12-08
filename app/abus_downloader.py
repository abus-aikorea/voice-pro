import os
import gradio as gr
from yt_dlp import YoutubeDL
from yt_dlp.postprocessor import PostProcessor

from app.abus_path import cmd_rename_file, path_shorten

try:
    # Deno's official PyPI redistribution (see pyproject.toml). Its binary lands in the
    # venv's Scripts/ (bin/) folder, which is not necessarily on PATH, so resolve it here.
    from deno import find_deno_bin
except ImportError:
    find_deno_bin = None

import structlog
logger = structlog.get_logger()


class FilenameCollectorPP(PostProcessor):
    def __init__(self):
        super(FilenameCollectorPP, self).__init__(None)
        self.filenames = []

    def run(self, information):
        self.filenames.append(information["filepath"])
        return [], information
    

class ExceededMaximumDuration(Exception):
    def __init__(self, videoDuration, maxDuration, message):
        self.videoDuration = videoDuration
        self.maxDuration = maxDuration
        super().__init__(message)    
    
    
class YoutubeDownloader:
    def __init__(self):
        self.progress = gr.Progress()         
        
    def validate_path(self, path):
        try:
            shortened_path = path_shorten(path)
            cmd_rename_file(path, shortened_path)
        except ValueError as e:
            shortened_path = path
            logger.error(f"validate_path - Error: {e}")    

        return shortened_path
        
        
    @staticmethod
    def _js_runtimes():
        # Prefer the deno bundled in the app environment; otherwise leave yt-dlp's
        # default ({'deno': {}}), which looks deno up on PATH.
        if find_deno_bin is None:
            logger.warning("[abus_downloader.py] _js_runtimes - deno package not installed; YouTube downloads may fail. Run update to re-sync the environment.")
            return None
        try:
            deno_path = find_deno_bin()
        except Exception as e:
            logger.warning(f"[abus_downloader.py] _js_runtimes - bundled deno not found ({e}); falling back to deno on PATH.")
            return None
        return {'deno': {'path': deno_path}}


    def dl_progress_hook(self, d):
        if ('status' not in d):
            return
        if ('total_bytes' not in d) and ('total_bytes_estimate' not in d):
            return
        
        try:
            total_bytes = d["total_bytes"] if 'total_bytes' in d else (d["total_bytes_estimate"] if 'total_bytes_estimate' in d else 0)     
            downloaded_bytes = d["downloaded_bytes"]
            
            if d["status"] == "downloading" and total_bytes > 0:
                self.progress(int(downloaded_bytes / total_bytes * 100) / 100.0, desc="YouTube Downloader")
        except Exception as e:
            logger.error(f"[abus_downloader.py] dl_progress_hook - An error occurred: {e}")

   
    def yt_download(self, url: str, download_folder: str, quality: str = "good", maxDuration: int = None):       
        ydl_opts = {}
        ydl_opts['keepvideo'] = False
        ydl_opts['progress_hooks'] = [self.dl_progress_hook]
        ydl_opts['playlist_items'] = '1'
        
        # User-Agent는 yt-dlp가 YouTube 클라이언트별로 직접 맞추므로 덮어쓰지 않는다.
        # (고정된 구형 Chrome UA는 오히려 포맷 추출 실패의 원인이 된다.)

        # YouTube는 JS 런타임(deno) + yt-dlp-ejs가 있어야 서명/n 파라미터를 풀 수 있다.
        js_runtimes = self._js_runtimes()
        if js_runtimes:
            ydl_opts['js_runtimes'] = js_runtimes

        # 작업 폴더(repo 루트)에 cookies.txt(Netscape 형식)가 있으면 모든 OS에서 사용
        # (로그인/연령 제한/봇 확인이 필요한 영상용).
        cookiefile_path = os.path.join(os.getcwd(), 'cookies.txt')
        if os.path.isfile(cookiefile_path):
            ydl_opts['cookiefile'] = cookiefile_path
            logger.info(f"[abus_downloader.py] yt_download - using cookie file: {cookiefile_path}")

        
        if quality == "best":
            ydl_opts['format'] = 'bestvideo[ext=mp4][vcodec^=avc1]+bestaudio[ext=m4a]/bestvideo[ext=webm][vcodec^=vp9]+bestaudio[ext=webm]/best'
        elif quality == "good":            
            ydl_opts['format'] = 'bestvideo[ext=mp4][vcodec^=avc1][height<=1080]+bestaudio[ext=m4a]/best[ext=mp4][vcodec^=avc1][height<=1080]/best'
        elif quality == "low":
            ydl_opts['format'] = 'bestvideo[ext=mp4][vcodec^=avc1][height<=720]+bestaudio[ext=m4a]/best[ext=mp4][vcodec^=avc1][height<=720]/best'

        ydl_opts['outtmpl'] = download_folder + '/%(title)s.f%(format_id)s.%(ext)s'

        filename_collector = FilenameCollectorPP()
        with YoutubeDL(ydl_opts) as ydl:
            if maxDuration and maxDuration > 0:
                info = ydl.extract_info(url, download=False)
                entries = "entries" in info and info["entries"] or [info]
                total_duration = 0

                # Compute total duration
                for entry in entries:
                    total_duration += float(entry["duration"])

                if total_duration >= maxDuration:
                    raise ExceededMaximumDuration(videoDuration=total_duration, maxDuration=maxDuration, message="Video is too long")

            ydl.add_post_processor(filename_collector)
            ydl.download([url])

        if len(filename_collector.filenames) <= 0:
            raise Exception("Cannot download " + url)
        
        
        valid_path = self.validate_path(filename_collector.filenames[0])
        return valid_path
                

                