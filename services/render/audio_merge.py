from pathlib import Path
import subprocess


class AudioMerge:

    def process(
        self,
        video_file,
        source_video,
        output_file
    ):

        video_file = Path(video_file).resolve()
        source_video = Path(source_video).resolve()
        output_file = Path(output_file).resolve()

        output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        command = [

            "ffmpeg",

            "-y",

            "-i",
            str(video_file),

            "-i",
            str(source_video),

            "-map",
            "0:v:0",

            "-map",
            "1:a:0?",

            "-c:v",
            "copy",

            "-c:a",
            "aac",

            "-b:a",
            "192k",

            "-shortest",

            str(output_file)

        ]

        print("=" * 60)
        print("MERGING AUDIO")
        print("=" * 60)

        print(" ".join(command))

        subprocess.run(
            command,
            check=True
        )

        print()

        print("Audio merged.")

        print(output_file)


audio_merge = AudioMerge()