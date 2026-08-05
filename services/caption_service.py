from pathlib import Path
import json
import subprocess
import shutil


class CaptionService:

    def __init__(self):

        self.ffmpeg = shutil.which("ffmpeg")

        if not self.ffmpeg:
            raise RuntimeError("FFmpeg was not found.")

    def create_srt(
        self,
        transcript_file,
        clip_start,
        clip_end,
        output_srt
    ):

        transcript_file = Path(transcript_file)
        output_srt = Path(output_srt)

        with open(transcript_file, "r", encoding="utf-8") as f:
            transcript_data = json.load(f)

        # Supports:
        # [ {...}, {...} ]
        # { "segments": [ {...}, {...} ] }
        # { "transcript": [ {...}, {...} ] }
        if isinstance(transcript_data, list):
            segments = transcript_data

        elif isinstance(transcript_data, dict):
            segments = (
                transcript_data.get("segments")
                or transcript_data.get("transcript")
                or transcript_data.get("items")
                or []
            )

        else:
            segments = []

        print(f"Transcript segments found: {len(segments)}")
        print(f"Looking for captions between {clip_start} and {clip_end}")

        captions = []
        caption_number = 1

        for segment in segments:

            if not isinstance(segment, dict):
                continue

            text = str(
                segment.get("text")
                or segment.get("content")
                or segment.get("sentence")
                or ""
            ).strip()

            if not text:
                continue

            # Common timestamp formats
            start = segment.get("start")

            if start is None:
                start = segment.get("start_time")

            if start is None:
                start = segment.get("offset")

            end = segment.get("end")

            if end is None:
                end = segment.get("end_time")

            # Some transcript APIs return:
            # { "offset": 10, "duration": 4 }
            if end is None and start is not None:
                duration = segment.get("duration")

                if duration is not None:
                    end = float(start) + float(duration)

            if start is None or end is None:
                continue

            start = float(start)
            end = float(end)

            # Segment does not overlap the selected clip.
            if end < clip_start or start > clip_end:
                continue

            relative_start = max(start, clip_start) - clip_start
            relative_end = min(end, clip_end) - clip_start

            # Avoid invalid SRT entries.
            if relative_end <= relative_start:
                continue

            captions.append(
                {
                    "number": caption_number,
                    "start": relative_start,
                    "end": relative_end,
                    "text": text
                }
            )

            caption_number += 1

        if not captions:
            print("No matching captions found.")
            print("First transcript segment for debugging:")

            if segments:
                print(segments[0])

            raise ValueError(
                "No transcript captions found for this clip."
            )

        output_srt.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(output_srt, "w", encoding="utf-8") as f:

            for caption in captions:

                f.write(f"{caption['number']}\n")

                f.write(
                    f"{self._format_time(caption['start'])} --> "
                    f"{self._format_time(caption['end'])}\n"
                )

                f.write(f"{caption['text']}\n\n")

        print(f"SRT captions created: {len(captions)}")

        return output_srt

    def _format_time(self, seconds):

        seconds = max(0, float(seconds))

        total_milliseconds = int(round(seconds * 1000))

        hours = total_milliseconds // 3_600_000
        total_milliseconds %= 3_600_000

        minutes = total_milliseconds // 60_000
        total_milliseconds %= 60_000

        secs = total_milliseconds // 1000
        milliseconds = total_milliseconds % 1000

        return (
            f"{hours:02d}:{minutes:02d}:{secs:02d},"
            f"{milliseconds:03d}"
        )

    def burn_captions(
        self,
        input_file,
        srt_file,
        output_file
    ):

        input_file = Path(input_file)
        srt_file = Path(srt_file)
        output_file = Path(output_file)

        output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        srt_path = str(
            srt_file.resolve()
        ).replace("\\", "/")

        # Required for Windows paths such as D:\Project\...
        srt_path = srt_path.replace(":", "\\:")

        subtitle_filter = (
            f"subtitles='{srt_path}':"
            "force_style="
            "'FontName=Arial,"
            "FontSize=22,"
            "PrimaryColour=&H00FFFFFF,"
            "OutlineColour=&H00000000,"
            "BorderStyle=1,"
            "Outline=3,"
            "Shadow=1,"
            "Alignment=2,"
            "MarginV=170'"
        )

        command = [
            self.ffmpeg,
            "-y",
            "-i",
            str(input_file),
            "-vf",
            subtitle_filter,
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "20",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            str(output_file)
        ]

        print("Burning captions...")

        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise RuntimeError(
                "FFmpeg caption burn failed:\n\n"
                + result.stderr
            )

        if not output_file.exists():
            raise RuntimeError(
                "Captioned video was not created."
            )

        print("Captioned video created.")

        return output_file


caption_service = CaptionService()