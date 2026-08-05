from pathlib import Path
import requests

from yt_dlp import YoutubeDL


class YouTubeService:

    def metadata(self, url):

        ydl_opts = {
            "quiet": False,
            "skip_download": True,
            "noplaylist": True,
            "extractor_args": {
                "youtube": {
                    "player_client": [
                        "android",
                        "web",
                        "tv"
                    ]
                }
            }
        }

        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(
                str(url),
                download=False
            )

        return {
            "video_id": info.get("id", ""),
            "title": info.get("title", ""),
            "channel": info.get("uploader", ""),
            "duration": info.get("duration", 0),
            "views": info.get("view_count", 0),
            "likes": info.get("like_count", 0),
            "upload_date": info.get("upload_date", ""),
            "description": info.get("description", ""),
            "thumbnail": info.get("thumbnail", "")
        }

    def download_thumbnail(self, thumbnail_url, project_folder):

        if not thumbnail_url:
            print("Thumbnail URL not available.")
            return None

        project_folder = Path(project_folder)
        output_file = project_folder / "input" / "thumbnail.jpg"

        output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        print("Downloading thumbnail...")

        response = requests.get(
            thumbnail_url,
            timeout=30
        )

        response.raise_for_status()

        with open(output_file, "wb") as file:
            file.write(response.content)

        print(f"Thumbnail saved: {output_file}")

        return output_file


youtube_service = YouTubeService()