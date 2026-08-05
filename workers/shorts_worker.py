from pathlib import Path

from services.shorts_service import shorts_service


class ShortsWorker:

    def process(self, project_folder):

        project_folder = Path(project_folder)

        clips_folder = project_folder / "clips"
        output_folder = project_folder / "output"

        if not clips_folder.exists():
            raise FileNotFoundError(
                f"Clips folder not found: {clips_folder}"
            )

        clip_files = sorted(
            clips_folder.glob("clip_*.mp4")
        )

        if not clip_files:
            raise ValueError(
                "No clip files found in clips folder."
            )

        print("=" * 60)
        print("VERTICAL SHORTS GENERATION")
        print("=" * 60)
        print(f"Clips found: {len(clip_files)}")

        created = []

        for index, clip_file in enumerate(
            clip_files,
            start=1
        ):

            output_file = (
                output_folder
                / f"short_{index:03d}.mp4"
            )

            if output_file.exists():
                print(
                    f"Short {index} already exists. Skipping."
                )
                created.append(output_file)
                continue

            print("-" * 60)
            print(f"Creating Short {index}")

            short_file = shorts_service.make_vertical(
                clip_file,
                output_file
            )

            created.append(short_file)

        print("=" * 60)
        print(f"Vertical Shorts created: {len(created)}")

        return created


shorts_worker = ShortsWorker()