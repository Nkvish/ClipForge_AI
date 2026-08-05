import cv2
import mediapipe as mp


class FaceDetector:

    def __init__(self):

        self.face = mp.solutions.face_detection.FaceDetection(
            model_selection=1,
            min_detection_confidence=0.5
        )

    def detect(self, frame):

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        results = self.face.process(rgb)

        faces = []

        if results.detections:

            h, w, _ = frame.shape

            for det in results.detections:

                box = det.location_data.relative_bounding_box

                faces.append({

                    "x": int(box.xmin * w),

                    "y": int(box.ymin * h),

                    "w": int(box.width * w),

                    "h": int(box.height * h)

                })

        return faces


face_detector = FaceDetector()