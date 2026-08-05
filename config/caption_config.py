from dataclasses import dataclass


@dataclass
class CaptionConfig:

    font: str = "Montserrat"
    font_size: int = 72

    primary_color: str = "&H00FFFFFF"
    highlight_color: str = "&H0000FFFF"
    outline_color: str = "&H000000"
    back_color: str = "&H80000000"

    bold: int = 1
    outline: int = 4
    shadow: int = 1

    alignment: int = 2
    margin_v: int = 220

    effect: str = "k"


caption_config = CaptionConfig()