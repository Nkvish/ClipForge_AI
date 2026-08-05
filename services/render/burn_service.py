from pathlib import Path
import subprocess


class BurnService:

    def process(
        self,
        input_video,
        ass_file,
        output_video
    ):

        input_video = str(Path(input_video).resolve())
        output_video = str(Path(output_video).resolve())

        # FFmpeg requires escaping Windows drive letters
        ass_path = (
            str(Path(ass_file).resolve())
            .replace("\\", "/")
            .replace(":", "\\:")
        )

        Path(output_video).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        command = [
            "ffmpeg",
            "-y",

            "-fflags",
            "+genpts",

            "-i",
            input_video,

            "-fps_mode",
            "cfr",

            "-r",
            "30",

            "-vf",
            f"ass='{ass_path}'",

            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-pix_fmt",
            "yuv420p",

            "-c:a",
            "copy",

            "-movflags",
            "+faststart",

            output_video,
        ]

        print("=" * 60)
        print("Executing:")
        print(" ".join(command))
        print("=" * 60)

        subprocess.run(command, check=True)

        print("Saved:", output_video)


burn_service = BurnService()