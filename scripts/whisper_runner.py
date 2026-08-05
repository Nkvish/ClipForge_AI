import sys
import json
from pathlib import Path
import whisperx
import torch


def main():

    if len(sys.argv) != 3:
        print("Usage:")
        print("python whisper_runner.py <video_file> <output_json>")
        return

    video_file = sys.argv[1]
    output_json = sys.argv[2]

    device = "cuda" if torch.cuda.is_available() else "cpu"

    print("=" * 60)
    print("WHISPERX")
    print("=" * 60)
    print("Device :", device)

    print("Loading model...")

    model = whisperx.load_model(
        "base",
        device=device
    )

    print("Transcribing...")

    result = model.transcribe(video_file)

    print("Aligning words...")

    model_a, metadata = whisperx.load_align_model(
        language_code=result["language"],
        device=device
    )

    aligned = whisperx.align(
        result["segments"],
        model_a,
        metadata,
        video_file,
        device
    )

    Path(output_json).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(
            aligned,
            f,
            indent=4,
            ensure_ascii=False
        )

    print("Saved:", output_json)


if __name__ == "__main__":
    main()