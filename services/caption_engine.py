import json

from pathlib import Path


class CaptionEngine:

    def load_style(self):

        with open(
            "config/caption_style.json",
            encoding="utf8"
        ) as f:

            return json.load(f)

    def split_words(self, text):

        return text.split()

    def group_words(
        self,
        words,
        max_words
    ):

        result = []

        current = []

        for w in words:

            current.append(w)

            if len(current) == max_words:

                result.append(current)

                current = []

        if current:

            result.append(current)

        return result


caption_engine = CaptionEngine()