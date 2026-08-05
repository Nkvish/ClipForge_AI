import sys
from pathlib import Path

# Make project root importable
sys.path.insert(0, str(Path(__file__).parent))

from services.render.crop_service import crop_service

if len(sys.argv) != 3:
    print("Usage:")
    print("python crop_runner.py input.mp4 output.mp4")
    sys.exit(1)

crop_service.process(
    sys.argv[1],
    sys.argv[2]
)