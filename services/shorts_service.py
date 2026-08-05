from pathlib import Path
import subprocess
import shutil


class ShortsService:

    def __init__(self):

        self.ffmpeg = shutil.which("ffmpeg")

        if not self.ffmpeg:
            raise RuntimeError("FFmpeg was not found.")

    def make_vertical(self, input_file, output_file):

        input_file = Path(input_file)
        output_file = Path(output_file)

        output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # 1080x1920 vertical video.
        # It crops the center area of the original video.
        video_filter = (
            "scale=1080:1920:"
            "force_original_aspect_ratio=increase,"
            "crop=1080:1920,"
            "setsar=1"
        )

        command = [
            self.ffmpeg,
            "-y",
            "-i",
            str(input_file),
            "-vf",
            video_filter,
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "20",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            str(output_file)
        ]

        print("Creating vertical Shorts video...")
        print("Input :", input_file)
        print("Output:", output_file)

        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise RuntimeError(
                "FFmpeg vertical conversion failed:\n\n"
                + result.stderr
            )

        if not output_file.exists():
            raise RuntimeError(
                "Vertical video was not created."
            )

        print("Vertical video created.")

        return output_file


shorts_service = ShortsService()