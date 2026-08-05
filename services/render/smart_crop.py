import cv2

from config.video_config import video_config


class SmartCrop:

    def __init__(self):

        self.margin = 0.10

    ############################################################

    def crop(
        self,
        frame,
        tracking
    ):

        h, w = frame.shape[:2]

        output_w = video_config.OUTPUT_WIDTH
        output_h = video_config.OUTPUT_HEIGHT

        crop_width = int(
            h *
            output_w /
            output_h
        )

        crop_width = min(crop_width, w)

        center = tracking["center_x"]

        if tracking["face"]:

            look_ahead = int(tracking["width"] * 0.20)

            center += look_ahead

        left = int(
            center -
            crop_width / 2
        )

        if left < 0:
            left = 0

        if left + crop_width > w:
            left = w - crop_width

        crop = frame[
            :,
            left:left + crop_width
        ]

        crop = cv2.resize(

            crop,

            (

                output_w,

                output_h

            ),

            interpolation=cv2.INTER_CUBIC

        )

        return crop


smart_crop = SmartCrop()