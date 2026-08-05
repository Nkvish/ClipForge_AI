import subprocess
from pathlib import Path


class FFmpegService:

    def cut_clip(
        self,
        source_video,
        output_video,
        start,
        end
    ):

        duration = end - start

        command = [

            "ffmpeg",

            "-y",

            "-i",
            str(source_video),

            "-ss",
            f"{start:.3f}",

            "-t",
            f"{duration:.3f}",

            "-avoid_negative_ts",
            "make_zero",

            "-fflags",
            "+genpts",

            "-fps_mode",
            "cfr",

            "-r",
            "30",

            "-c:v",
            "libx264",

            "-preset",
            "fast",

            "-pix_fmt",
            "yuv420p",

            "-c:a",
            "aac",

            "-ar",
            "48000",

            str(output_video)

        ]

        print("Running:")
        print(" ".join(command))

        subprocess.run(
            command,
            check=True
        )


ffmpeg_service = FFmpegService()