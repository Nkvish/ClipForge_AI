from services.whisper.whisperx_service import whisperx_service

whisperx_service.transcribe(
    "projects/PRJ000001/input/source.mp4",
    "projects/PRJ000001/input"
)