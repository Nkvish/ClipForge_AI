import json
from pathlib import Path

from services.caption_service import caption_service


class CaptionWorker:

    def process(self, project_folder):

        project_folder = Path(project_folder)

        clips_json = project_folder / "ai" / "clips.json"

        # Your transcript is saved in the project root.
        transcript_json = project_folder / "transcript.json"

        output_folder = project_folder / "output"
        captions_folder = project_folder / "captions"

        if not clips_json.exists():
            raise FileNotFoundError(
                f"Missing clips file: {clips_json}"
            )

        if not transcript_json.exists():
            raise FileNotFoundError(
                f"Missing transcript file: {transcript_json}"
            )

        with open(clips_json, "r", encoding="utf-8") as f:
            clips_data = json.load(f)

        clips = clips_data.get("clips", [])

        if not clips:
            raise ValueError(
                "No clips found in clips.json"
            )

        print("=" * 60)
        print("CAPTION GENERATION")
        print("=" * 60)

        created = []

        for index, clip in enumerate(clips, start=1):

            clip_start = float(clip["start"])
            clip_end = float(clip["end"])

            input_video = (
                output_folder
                / f"short_{index:03d}.mp4"
            )

            srt_file = (
                captions_folder
                / f"short_{index:03d}.srt"
            )

            output_video = (
                output_folder
                / f"short_{index:03d}_captioned.mp4"
            )

            if not input_video.exists():
                print(
                    f"Skipping Short {index}: "
                    f"not found: {input_video}"
                )
                continue

            print("-" * 60)
            print(f"Creating captions for Short {index}")
            print(f"Clip range: {clip_start} → {clip_end}")

            caption_service.create_srt(
                transcript_json,
                clip_start,
                clip_end,
                srt_file
            )

            caption_service.burn_captions(
                input_video,
                srt_file,
                output_video
            )

            created.append(output_video)

        print("=" * 60)
        print(
            f"Captioned Shorts created: {len(created)}"
        )

        return created


caption_worker = CaptionWorker()