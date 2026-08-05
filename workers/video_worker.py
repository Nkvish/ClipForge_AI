from pathlib import Path

from services.video_service import video_service


class VideoWorker:

    def process(
        self,
        project_folder,
        youtube_url
    ):

        print("=" * 60)
        print("VIDEO DOWNLOAD")
        print("=" * 60)

        video = video_service.download(
            youtube_url,
            project_folder
        )

        if not Path(video).exists():

            raise Exception(
                "Video download failed."
            )

        print(f"Saved : {video}")

        return video


video_worker = VideoWorker()