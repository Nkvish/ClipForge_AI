import cv2

from services.render.face_detector import face_detector


class MotionTracker:

    def __init__(self):

        self.center_x = None
        self.center_y = None

        self.alpha = 0.15

    #######################################################

    def smooth(
        self,
        old,
        new
    ):

        if old is None:
            return new

        return old + self.alpha * (new - old)

    #######################################################

    def process(
        self,
        frame
    ):

        h, w = frame.shape[:2]

        faces = face_detector.detect(frame)

        if len(faces) == 0:

            if self.center_x is None:

                self.center_x = w // 2
                self.center_y = h // 2

            return {

                "center_x": int(self.center_x),
                "center_y": int(self.center_y),
                "width": w,
                "height": h,
                "face": False

            }

        face = max(

            faces,

            key=lambda f: f["w"] * f["h"]

        )

        target_x = face["x"] + face["w"] // 2
        target_y = face["y"] + face["h"] // 2

        self.center_x = self.smooth(
            self.center_x,
            target_x
        )

        self.center_y = self.smooth(
            self.center_y,
            target_y
        )

        return {

            "center_x": int(self.center_x),
            "center_y": int(self.center_y),
            "width": face["w"],
            "height": face["h"],
            "face": True

        }


motion_tracker = MotionTracker()