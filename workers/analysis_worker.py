import json
from pathlib import Path

from services.ai.router import ai_router
from services.clip_validator import clip_validator
from utils.transcript_utils import transcript_utils


class AnalysisWorker:

    def process(self, project_folder):

        print("=" * 60)
        print("AI ANALYSIS")
        print("=" * 60)

        project_folder = Path(project_folder)

        transcript = transcript_utils.build_prompt(
            project_folder
        )

        print("Sending transcript to AI Router...")

        system_prompt = Path(
            "prompts/viral_prompt.txt"
        ).read_text(
            encoding="utf-8"
        )

        response = ai_router.analyze(
            system_prompt,
            transcript
        )

        print(f"AI Provider : {response['provider']}")

        if "model" in response:
            print(f"Model       : {response['model']}")

        clips_data = response["result"]

        if "clips" not in clips_data:
            raise Exception(
                "AI did not return a valid 'clips' array."
            )

        converted_clips = []

        for clip in clips_data["clips"]:

            if (
                "start_segment" not in clip
                or "end_segment" not in clip
            ):
                print("Skipping invalid clip: segment numbers missing")
                continue

            start, end = transcript_utils.segment_to_time(
                project_folder,
                clip["start_segment"],
                clip["end_segment"]
            )

            clip["start"] = round(start, 2)
            clip["end"] = round(end, 2)

            converted_clips.append(clip)

        print("=" * 60)
        print("CLIP VALIDATION")
        print("=" * 60)

        valid_clips = clip_validator.validate(
            converted_clips
        )

        clips_data["clips"] = valid_clips

        output = (
            project_folder
            / "ai"
            / "clips.json"
        )

        output.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            output,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                clips_data,
                f,
                indent=4,
                ensure_ascii=False
            )

        print(f"Saved {output}")
        print(f"Valid clips: {len(valid_clips)}")

        return clips_data


analysis_worker = AnalysisWorker()