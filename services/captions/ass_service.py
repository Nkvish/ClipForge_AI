from pathlib import Path
import json
import math

from config.caption_config import caption_config


class ASSService:

    def seconds(self, t):
        h = int(t // 3600)
        m = int((t % 3600) // 60)
        s = t % 60
        return f"{h}:{m:02d}:{s:05.2f}"

    def create(
        self,
        whisper_json,
        output_ass,
    ):

        with open(whisper_json, encoding="utf8") as f:
            data = json.load(f)

        output = Path(output_ass)
        output.parent.mkdir(parents=True, exist_ok=True)

        with open(output, "w", encoding="utf8") as ass:

            ass.write(f"""[Script Info]
ScriptType: v4.00+
PlayResX:1080
PlayResY:1920
WrapStyle:2
ScaledBorderAndShadow:yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding

Style: Default,{caption_config.font},{caption_config.font_size},{caption_config.primary_color},{caption_config.highlight_color},{caption_config.outline_color},{caption_config.back_color},{caption_config.bold},0,0,0,100,100,0,0,1,{caption_config.outline},{caption_config.shadow},{caption_config.alignment},60,60,{caption_config.margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""")

            for seg in data["segments"]:

                if "words" not in seg:
                    continue

                words = [
                    w for w in seg["words"]
                    if "start" in w and "end" in w
                ]

                if not words:
                    continue

                # Use actual word timings instead of segment timings
                dialogue_start = words[0]["start"]
                dialogue_end = words[-1]["end"]

                cumulative = 0
                line = ""

                for word in words:

                    relative_start = word["start"] - dialogue_start
                    relative_end = word["end"] - dialogue_start

                    gap = max(
                        0,
                        math.floor(relative_start * 100) - cumulative
                    )

                    duration = max(
                        1,
                        math.floor(
                            (relative_end - relative_start) * 100
                        )
                    )

                    if gap > 0:
                        line += "{\\k" + str(gap) + "}"

                    clean_word = word["word"].strip()

                    line += (
                        "{\\kf"
                        + str(duration)
                        + "}"
                        + clean_word
                        + " "
                    )

                    cumulative += gap + duration

                ass.write(
                    f"Dialogue: 0,"
                    f"{self.seconds(dialogue_start)},"
                    f"{self.seconds(dialogue_end)},"
                    f"Default,,0,0,0,,"
                    f"{line.strip()}\n"
                )

        print("ASS saved:", output)


ass_service = ASSService()