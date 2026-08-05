from services.srt_service import srt_service
import services.srt_service as ss

print("Loaded from:")
print(ss.__file__)

srt_service.create(
    "projects/PRJ000001"
)