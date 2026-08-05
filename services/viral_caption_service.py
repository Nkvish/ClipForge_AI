from pathlib import Path
import json
import subprocess
import shutil
import re


class ViralCaptionService:

    def __init__(self):

        self.ffmpeg = shutil.which("ffmpeg")

        if not self.ffmpeg:
            raise RuntimeError("FFmpeg was not found.")

    def _format_time(self, seconds):

        seconds = max(0, float(seconds))

        total_ms = int(round(seconds * 1000))

        hours = total_ms // 3_600_000
        total_ms %= 3_600_000

        minutes = total_ms // 60_000
        total_ms %= 60_000

        secs = total_ms // 1000
        milliseconds = total_ms % 1000

        return (
            f"{hours:02d}:{minutes:02d}:{secs:02d},"
            f"{milliseconds:03d}"
        )

    def _clean_text(self, text):

        text = str(text).strip()
        text = re.sub(r"\s+", " ", text)

        return text

    def _split_caption(self, text, max_words=4):

        words = self._clean_text(text).split()

        if not words:
            return []

        groups = []

        for i in range(0, len(words), max_words):
            groups.append(
                " ".join(words[i:i + max_words])
            )

        return groups

    def create_ass(
        self,
        transcript_file,
        clip_start,
        clip_end,
        output_ass,
        hook_text=""
    ):

        transcript_file = Path(transcript_file)
        output_ass = Path(output_ass)

        with open(transcript_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        if isinstance(data, list):
            segments = data
        else:
            segments = (
                data.get("segments")
                or data.get("transcript")
                or data.get("items")
                or []
            )

        output_ass.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        lines = []

        # ASS header and styles.
        lines.append("[Script Info]")
        lines.append("ScriptType: v4.00+")
        lines.append("PlayResX: 1080")
        lines.append("PlayResY: 1920")
        lines.append("WrapStyle: 2")
        lines.append("ScaledBorderAndShadow: yes")
        lines.append("")

        lines.append("[V4+ Styles]")
        lines.append(
            "Format: Name,Fontname,Fontsize,PrimaryColour,"
            "SecondaryColour,OutlineColour,BackColour,"
            "Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,"
            "Spacing,Angle,BorderStyle,Outline,Shadow,"
            "Alignment,MarginL,MarginR,MarginV,Encoding"
        )

        # Bottom captions: white text with black outline.
        lines.append(
            "Style: Caption,Arial,74,&H00FFFFFF,&H0000FFFF,"
            "&H00000000,&H80000000,1,0,0,0,100,100,0,0,"
            "1,5,2,2,70,70,230,1"
        )

        # Top hook: yellow text with black outline.
        lines.append(
            "Style: Hook,Arial,64,&H0000FFFF,&H0000FFFF,"
            "&H00000000,&H80000000,1,0,0,0,100,100,0,0,"
            "1,5,2,8,70,70,120,1"
        )

        lines.append("")
        lines.append("[Events]")
        lines.append(
            "Format: Layer,Start,End,Style,Name,"
            "MarginL,MarginR,MarginV,Effect,Text"
        )

        # Add optional hook title at top.
        if hook_text:
            hook_text = self._clean_text(hook_text).upper()
            hook_text = hook_text.replace(",", "\\,")

            lines.append(
                "Dialogue: 1,0:00:00.00,0:00:04.00,"
                f"Hook,,0,0,0,,{hook_text}"
            )

        caption_count = 0

        for segment in segments:

            if not isinstance(segment, dict):
                continue

            text = self._clean_text(
                segment.get("text")
                or segment.get("content")
                or segment.get("sentence")
                or ""
            )

            if not text:
                continue

            start = (
                segment.get("start")
                or segment.get("start_time")
                or segment.get("offset")
            )

            end = (
                segment.get("end")
                or segment.get("end_time")
            )

            if end is None and start is not None:
                duration = segment.get("duration")

                if duration is not None:
                    end = float(start) + float(duration)

            if start is None or end is None:
                continue

            start = float(start)
            end = float(end)

            if end < clip_start or start > clip_end:
                continue

            relative_start = max(start, clip_start) - clip_start
            relative_end = min(end, clip_end) - clip_start

            if relative_end <= relative_start:
                continue

            chunks = self._split_caption(
                text,
                max_words=4
            )

            if not chunks:
                continue

            total_duration = relative_end - relative_start
            chunk_duration = total_duration / len(chunks)

            for chunk_index, chunk in enumerate(chunks):

                chunk_start = (
                    relative_start
                    + chunk_index * chunk_duration
                )

                chunk_end = min(
                    relative_end,
                    chunk_start + chunk_duration
                )

                # ASS timestamp format is H:MM:SS.CS
                start_time = self._ass_time(chunk_start)
                end_time = self._ass_time(chunk_end)

                # Make words uppercase and add a small pop animation.
                chunk = chunk.upper()
                chunk = chunk.replace(",", "\\,")
                chunk = chunk.replace("{", "\\{")
                chunk = chunk.replace("}", "\\}")

                animated_text = (
                    "{\\fscx85\\fscy85"
                    "\\t(0,120,\\fscx100\\fscy100)}"
                    f"{chunk}"
                )

                lines.append(
                    "Dialogue: 2,"
                    f"{start_time},{end_time},"
                    "Caption,,0,0,0,,"
                    f"{animated_text}"
                )

                caption_count += 1

        if caption_count == 0:
            raise ValueError(
                "No viral captions could be created."
            )

        with open(output_ass, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        print(f"Viral caption lines created: {caption_count}")

        return output_ass

    def _ass_time(self, seconds):

        seconds = max(0, float(seconds))

        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        centiseconds = int(
            round((seconds - int(seconds)) * 100)
        )

        if centiseconds >= 100:
            secs += 1
            centiseconds = 0

        return (
            f"{hours}:{minutes:02d}:{secs:02d}."
            f"{centiseconds:02d}"
        )

    def burn_ass(
        self,
        input_file,
        ass_file,
        output_file
    ):

        input_file = Path(input_file)
        ass_file = Path(ass_file)
        output_file = Path(output_file)

        output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        ass_path = str(
            ass_file.resolve()
        ).replace("\\", "/")

        ass_path = ass_path.replace(":", "\\:")

        video_filter = f"ass='{ass_path}'"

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
            "copy",
            "-movflags",
            "+faststart",
            str(output_file)
        ]

        print("Burning viral captions...")

        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise RuntimeError(
                "FFmpeg viral caption burn failed:\n\n"
                + result.stderr
            )

        if not output_file.exists():
            raise RuntimeError(
                "Viral caption video was not created."
            )

        print("Viral caption video created.")

        return output_file


viral_caption_service = ViralCaptionService()