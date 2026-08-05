import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from services.render.render_service import render_service

render_service.render(

    "PRJ000001",

    "clip_001.mp4"

)