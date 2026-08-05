from pathlib import Path


class SubtitleAnimator:

    def process(
        self,
        ass_file
    ):

        ass_file = Path(ass_file)

        if not ass_file.exists():
            raise FileNotFoundError(ass_file)

        with open(
            ass_file,
            "r",
            encoding="utf8"
        ) as f:

            lines = f.readlines()

        new_lines = []

        for line in lines:

            if not line.startswith("Dialogue"):

                new_lines.append(line)
                continue

            parts = line.split(",", 9)

            if len(parts) < 10:

                new_lines.append(line)
                continue

            text = parts[9].strip()

            text = self.animate(text)

            parts[9] = text + "\n"

            new_lines.append(",".join(parts))

        with open(
            ass_file,
            "w",
            encoding="utf8"
        ) as f:

            f.writelines(new_lines)

        print("Subtitle animation applied.")

    ##########################################################

    def animate(
        self,
        text
    ):

        return (

            "{\\fad(120,120)}"

            "{\\blur0.6}"

            "{\\bord5}"

            "{\\shad2}"

            "{\\fscx100}"

            "{\\fscy100}"

            + text

        )


subtitle_animator = SubtitleAnimator()