import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from workers.render_worker import render_worker

render_worker.process(
    "PRJ000001",
    "clip_001.mp4"
)

from workers.render_worker import render_worker

render_worker.process(
    "PRJ000001",
    "clip_001.mp4"
)