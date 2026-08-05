class RenderConfig:

    # Crop
    OUTPUT_WIDTH = 1080
    OUTPUT_HEIGHT = 1920

    # FFmpeg
    VIDEO_CODEC = "libx264"
    PRESET = "fast"
    CRF = 23

    # Caption
    ASS_FILENAME = "captions.ass"

    # Output
    FINAL_FOLDER = "final"


render_config = RenderConfig()