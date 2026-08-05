import json
from pathlib import Path


class TranscriptUtils:

    def load(self, project_folder):

        file = (Path(project_folder) / "input" / "transcript.json")

        with open(file, encoding="utf-8") as f:

            return json.load(f)

    def build_prompt(self, project_folder):

        transcript = self.load(project_folder)

        lines = []

        for i, row in enumerate(transcript):

            lines.append(
                f"[{i}] {row['text']}"
            )

        return "\n".join(lines)

    def segment_to_time(
        self,
        project_folder,
        start_segment,
        end_segment
    ):

        transcript = self.load(project_folder)

        start = transcript[start_segment]["start"]

        last = transcript[end_segment]

        end = last["start"] + last["duration"]

        return start, end


transcript_utils = TranscriptUtils()