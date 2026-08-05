from youtube_transcript_api import YouTubeTranscriptApi
import json
from pathlib import Path


class TranscriptService:

    def get_video_id(self, url):

        if "watch?v=" in url:
            return url.split("watch?v=")[1].split("&")[0]

        if "youtu.be/" in url:
            return url.split("youtu.be/")[1].split("?")[0]

        raise Exception("Invalid YouTube URL")

    def download(self, url):

        video_id = self.get_video_id(url)

        transcript = YouTubeTranscriptApi.get_transcript(video_id)

        return transcript

    def save(self, transcript, folder):

        folder = Path(folder)

        json_file = folder / "input" / "transcript.json"

        txt_file = folder / "input" / "transcript.txt"

        indexed_file = folder / "input" / "transcript_indexed.txt"

        with open(json_file, "w", encoding="utf-8") as f:
            json.dump(
                transcript,
                f,
                indent=4,
                ensure_ascii=False
            )

        with open(txt_file, "w", encoding="utf-8") as f:

            for row in transcript:
                f.write(row["text"] + "\n")

        with open(indexed_file, "w", encoding="utf-8") as f:

            for i, row in enumerate(transcript):

                f.write(
                    f"[{i}] "
                    f"({row['start']:.2f}s)"
                    f" {row['text']}\n"
                )


transcript_service = TranscriptService()