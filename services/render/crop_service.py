import cv2

from services.render.motion_tracker import motion_tracker
from services.render.smart_crop import smart_crop


class CropService:

    def process(
        self,
        input_video,
        output_video
    ):

        cap = cv2.VideoCapture(str(input_video))

        if not cap.isOpened():
            raise RuntimeError(f"Cannot open {input_video}")

        fps = cap.get(cv2.CAP_PROP_FPS)

        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        print(f"Source : {width}x{height}")
        print(f"FPS    : {fps}")

        # -------------------------------------------------------
        # Prefer H264. Fallback to mp4v if unavailable.
        # -------------------------------------------------------

        fourcc = cv2.VideoWriter_fourcc(*"avc1")

        writer = cv2.VideoWriter(
            str(output_video),
            fourcc,
            fps,
            (1080, 1920)
        )

        if not writer.isOpened():

            print("H264 encoder unavailable.")
            print("Falling back to mp4v.")

            fourcc = cv2.VideoWriter_fourcc(*"mp4v")

            writer = cv2.VideoWriter(
                str(output_video),
                fourcc,
                fps,
                (1080, 1920)
            )

        if not writer.isOpened():
            raise RuntimeError("Cannot create output video.")

        frame_no = 0

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            frame_no += 1

            tracking = motion_tracker.process(frame)

            crop = smart_crop.crop(
                frame,
                tracking
            )

            writer.write(crop)

            if frame_no % 100 == 0:
                print(f"Processed {frame_no} frames")

        cap.release()
        writer.release()

        print()
        print("=" * 60)
        print("Crop completed")
        print("=" * 60)
        print("Frames :", frame_no)
        print("Saved  :", output_video)


crop_service = CropService()