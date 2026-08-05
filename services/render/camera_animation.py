import math


class CameraAnimation:

    def __init__(self):

        self.zoom = 1.0
        self.target_zoom = 1.08

        self.zoom_speed = 0.0008

        self.frame = 0

    ############################################################

    def next(
        self,
        tracking
    ):

        self.frame += 1

        if tracking["face"]:

            if self.zoom < self.target_zoom:

                self.zoom += self.zoom_speed

        else:

            if self.zoom > 1.0:

                self.zoom -= self.zoom_speed

        self.zoom = max(
            1.0,
            min(
                self.zoom,
                1.15
            )
        )

        pan = math.sin(
            self.frame / 80
        ) * 8

        tilt = math.sin(
            self.frame / 120
        ) * 4

        return {

            "zoom": self.zoom,

            "pan": pan,

            "tilt": tilt

        }


camera_animation = CameraAnimation()