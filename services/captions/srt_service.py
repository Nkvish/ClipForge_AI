from pathlib import Path
import json


class SRTService:

    def seconds_to_srt(self, seconds):

        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        ms = int((seconds - int(seconds)) * 1000)

        return f"{hours:02}:{minutes:02}:{secs:02},{ms:03}"

    def create(self, project_folder):

        project = Path(project_folder)

        transcript_file = (
            project
            / "input"
            / "transcript.json"
        )

        with open(transcript_file, "r", encoding="utf-8") as f:
            segments = json.load(f)

        captions_folder = project / "captions"
        captions_folder.mkdir(exist_ok=True)

        srt_file = captions_folder / "captions.srt"

        with open(srt_file, "w", encoding="utf-8") as out:

            for i, seg in enumerate(segments, start=1):

                start = float(seg["start"])
                duration = float(seg.get("duration", 0))
                end = start + duration

                out.write(f"{i}\n")
                out.write(
                    f"{self.seconds_to_srt(start)} --> {self.seconds_to_srt(end)}\n"
                )
                out.write(seg["text"].strip())
                out.write("\n\n")

        print(f"SRT saved: {srt_file}")

        return srt_file


srt_service = SRTService()