from pathlib import Path
import json
import whisperx


class WhisperXService:

    def __init__(self):
        self.model = None
        self.device = "cpu"

    def load(self):

        if self.model is None:

            print("Loading WhisperX model...")

            self.model = whisperx.load_model(
                "base",
                device=self.device,
                compute_type="int8"   # best for CPU
            )

    def transcribe(self, video_file, output_folder):

        self.load()

        print("Transcribing...")

        result = self.model.transcribe(
            str(video_file),
            batch_size=8
        )

        model_a, metadata = whisperx.load_align_model(
            language_code=result["language"],
            device=self.device
        )

        aligned = whisperx.align(
            result["segments"],
            model_a,
            metadata,
            str(video_file),
            self.device,
            return_char_alignments=False
        )

        output = Path(output_folder)
        output.mkdir(parents=True, exist_ok=True)

        outfile = output / "whisperx.json"

        with open(outfile, "w", encoding="utf-8") as f:
            json.dump(
                aligned,
                f,
                indent=4,
                ensure_ascii=False
            )

        print("Saved:", outfile)

        return outfile


whisperx_service = WhisperXService()