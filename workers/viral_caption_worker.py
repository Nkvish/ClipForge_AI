import json
from pathlib import Path

from services.viral_caption_service import viral_caption_service


class ViralCaptionWorker:

    def process(self, project_folder):

        project_folder = Path(project_folder)

        clips_json = project_folder / "ai" / "clips.json"

        # Supports both old and new project folder structures.
        transcript_json = project_folder / "transcript.json"

        if not transcript_json.exists():
            transcript_json = (
                project_folder
                / "input"
                / "transcript.json"
            )

        output_folder = project_folder / "output"
        captions_folder = project_folder / "captions"

        if not clips_json.exists():
            raise FileNotFoundError(
                f"Missing clips file: {clips_json}"
            )

        if not transcript_json.exists():
            raise FileNotFoundError(
                "Transcript file not found. Checked:\n"
                f"1. {project_folder / 'transcript.json'}\n"
                f"2. {project_folder / 'input' / 'transcript.json'}"
            )

        with open(clips_json, "r", encoding="utf-8") as f:
            clips_data = json.load(f)

        clips = clips_data.get("clips", [])

        if not clips:
            raise ValueError("No clips found in clips.json")

        print("=" * 60)
        print("VIRAL CAPTION GENERATION")
        print("=" * 60)
        print(f"Transcript: {transcript_json}")

        created = []

        for index, clip in enumerate(clips, start=1):

            clip_start = float(clip["start"])
            clip_end = float(clip["end"])

            input_video = (
                output_folder
                / f"short_{index:03d}.mp4"
            )

            ass_file = (
                captions_folder
                / f"short_{index:03d}_viral.ass"
            )

            output_video = (
                output_folder
                / f"short_{index:03d}_viral.mp4"
            )

            if not input_video.exists():
                print(
                    f"Skipping Short {index}: "
                    f"not found: {input_video}"
                )
                continue

            hook_text = (
                clip.get("title")
                or clip.get("hook")
                or "WATCH THIS"
            )

            print("-" * 60)
            print(f"Creating viral captions for Short {index}")
            print(f"Hook: {hook_text}")

            viral_caption_service.create_ass(
                transcript_json,
                clip_start,
                clip_end,
                ass_file,
                hook_text
            )

            viral_caption_service.burn_ass(
                input_video,
                ass_file,
                output_video
            )

            created.append(output_video)

        print("=" * 60)
        print(f"Viral Shorts created: {len(created)}")

        return created


viral_caption_worker = ViralCaptionWorker()