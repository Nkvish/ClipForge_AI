from pathlib import Path
import json

from services.ffmpeg_service import ffmpeg_service


class ClipWorker:

    def process(self, project_folder):

        print("=" * 60)
        print("CLIP GENERATION")
        print("=" * 60)

        project_folder = Path(project_folder)

        source = (
            project_folder
            / "input"
            / "source.mp4"
        )

        clips_json = (
            project_folder
            / "ai"
            / "clips.json"
        )

        if not source.exists():
            raise Exception(f"Source video not found: {source}")

        if not clips_json.exists():
            raise Exception(f"clips.json not found: {clips_json}")

        with open(clips_json, "r", encoding="utf-8") as f:
            data = json.load(f)

        clips = data["clips"]

        output_folder = project_folder / "clips"
        output_folder.mkdir(exist_ok=True)

        for i, clip in enumerate(clips, start=1):

            start = clip["start"]
            end = clip["end"]

            outfile = output_folder / f"clip_{i:03d}.mp4"

            print(f"\nCreating {outfile.name}")
            print(f"Start : {start}")
            print(f"End   : {end}")

            ffmpeg_service.cut_clip(
                source_video=source,
                output_video=outfile,
                start=start,
                end=end
            )

        print()
        print(f"Generated {len(clips)} clip(s)")


clip_worker = ClipWorker()