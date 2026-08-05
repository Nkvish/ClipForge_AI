
import json
from pathlib import Path

from services.youtube_service import youtube_service
from services.transcript_service import transcript_service


class YouTubeWorker:

    def process(self, url, project_folder):

        project_folder = Path(project_folder)

        input_folder = project_folder / "input"

        input_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        print("Reading YouTube metadata...")

        metadata = youtube_service.metadata(
            str(url)
        )

        metadata_file = input_folder / "metadata.json"

        with open(
            metadata_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                metadata,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(f"Metadata saved: {metadata_file}")

        youtube_service.download_thumbnail(
            metadata.get("thumbnail", ""),
            project_folder
        )

        print("Downloading transcript...")

        # transcript_service.download() expects full YouTube URL
        transcript = transcript_service.download(
            str(url)
        )

        transcript_json_file = input_folder / "transcript.json"

        with open(
            transcript_json_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                transcript,
                file,
                indent=4,
                ensure_ascii=False
            )

        transcript_text = "\n".join(
            item.get("text", "").strip()
            for item in transcript
            if item.get("text", "").strip()
        )

        transcript_txt_file = input_folder / "transcript.txt"

        transcript_txt_file.write_text(
            transcript_text,
            encoding="utf-8"
        )

        print(f"Transcript segments: {len(transcript)}")
        print(f"Transcript saved: {transcript_json_file}")
        print(f"Transcript text saved: {transcript_txt_file}")

        return metadata


youtube_worker = YouTubeWorker()
