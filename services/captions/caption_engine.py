import json
from pathlib import Path


class CaptionEngine:

    def __init__(self):

        self.style = json.loads(

            Path(
                "config/caption_style.json"
            ).read_text(
                encoding="utf-8"
            )

        )

    @property
    def font(self):
        return self.style["font"]

    @property
    def font_size(self):
        return self.style["font_size"]

    @property
    def primary_color(self):
        return self.style["primary_color"]

    @property
    def highlight_color(self):
        return self.style["highlight_color"]

    @property
    def outline_color(self):
        return self.style["outline_color"]

    @property
    def outline(self):
        return self.style["outline"]

    @property
    def shadow(self):
        return self.style["shadow"]

    @property
    def margin_bottom(self):
        return self.style["margin_bottom"]

    @property
    def alignment(self):
        return self.style["alignment"]

    @property
    def max_words(self):
        return self.style["max_words"]

    @property
    def highlight(self):
        return self.style["highlight"]

    @property
    def uppercase(self):
        return self.style["uppercase"]


caption_engine = CaptionEngine()