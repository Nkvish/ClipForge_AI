from pathlib import Path
import shutil
import os

from yt_dlp import YoutubeDL


class VideoService:

    def download(self, url, project_folder):

        input_folder = Path(project_folder) / "input"
        input_folder.mkdir(parents=True, exist_ok=True)

        output_file = input_folder / "source.mp4"

        if output_file.exists():
            print("Source video already exists.")
            return output_file

        ffmpeg = shutil.which("ffmpeg")

        print("FFmpeg =", ffmpeg)

        if ffmpeg is None:
            raise Exception("FFmpeg not found")

        ydl_opts = {

            # Single file download (avoids merge issues)
            "format": "best[ext=mp4]/best",

            "outtmpl": str(output_file),

            "ffmpeg_location": os.path.dirname(ffmpeg),

            "noplaylist": True,

            "quiet": False,

            "overwrites": True

        }

        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        return output_file


video_service = VideoService()