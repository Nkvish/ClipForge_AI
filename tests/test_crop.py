import subprocess

subprocess.run(
    [
        r"D:\Project\ClipForge_AI\.venv-crop\Scripts\python.exe",
        "crop_runner.py",
        r"projects\PRJ000001\clips\clip_001.mp4",
        r"projects\PRJ000001\cropped\clip_001.mp4",
    ],
    check=True,
)