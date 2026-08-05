from pathlib import Path
import shutil
import subprocess
import time

from services.captions.ass_service import ass_service
from services.render.burn_service import burn_service
from services.render.audio_merge import audio_merge
from services.render.subtitle_animator import subtitle_animator


class RenderPipeline:

    def __init__(self):

        self.root = Path(__file__).resolve().parents[2]

        self.crop_python = (
            self.root /
            ".venv-crop" /
            "Scripts" /
            "python.exe"
        )

        self.crop_runner = (
            self.root /
            "crop_runner.py"
        )

    ##########################################################

    def create_folders(self, project):

        folders = [

            project / "cropped",
            project / "captions",
            project / "render",
            project / "audio",
            project / "final"

        ]

        for folder in folders:

            folder.mkdir(
                parents=True,
                exist_ok=True
            )

    ##########################################################

    def smart_crop(
        self,
        input_video,
        output_video
    ):

        print()
        print("=" * 70)
        print("STEP 1 : SMART CROP")
        print("=" * 70)

        if not self.crop_python.exists():

            raise FileNotFoundError(
                f"Crop Python not found:\n{self.crop_python}"
            )

        if not self.crop_runner.exists():

            raise FileNotFoundError(
                f"crop_runner.py not found:\n{self.crop_runner}"
            )

        subprocess.run(

            [

                str(self.crop_python),

                str(self.crop_runner),

                str(input_video),

                str(output_video)

            ],

            check=True

        )

        print()

    ##########################################################

    def create_ass(
        self,
        whisper_json,
        ass_file
    ):

        print()
        print("=" * 70)
        print("STEP 2 : CREATE ASS")
        print("=" * 70)

        ass_service.create(

            str(whisper_json),

            str(ass_file)

        )

        print()

    ##########################################################

    def animate_subtitles(
        self,
        ass_file
    ):

        print()
        print("=" * 70)
        print("STEP 3 : ANIMATE SUBTITLES")
        print("=" * 70)

        subtitle_animator.process(

            str(ass_file)

        )

        print()

    ##########################################################

    def burn_video(
        self,
        cropped_video,
        ass_file,
        rendered_video
    ):

        print()
        print("=" * 70)
        print("STEP 4 : BURN SUBTITLES")
        print("=" * 70)

        burn_service.process(

            str(cropped_video),

            str(ass_file),

            str(rendered_video)

        )

        print()

    ##########################################################

    def merge_audio(
        self,
        original_video,
        rendered_video,
        final_video
    ):

        print()
        print("=" * 70)
        print("STEP 5 : MERGE AUDIO")
        print("=" * 70)

        # audio_merge expects:
        # process(rendered_video, source_video, output_video)

        audio_merge.process(

            str(rendered_video),

            str(original_video),

            str(final_video)

        )

        print()

    ##########################################################

    def cleanup(
        self,
        project
    ):

        print()
        print("=" * 70)
        print("STEP 6 : CLEANUP")
        print("=" * 70)

        temp = [

            project / "render"

            # During development keep these:
            # project / "cropped"
            # project / "audio"

        ]

        for folder in temp:

            if folder.exists():

                shutil.rmtree(folder)

        print("Temporary files removed.")
        print()

    ##########################################################

    def process(
        self,
        clip_path,
        whisper_json,
        project_folder,
        clip_name
    ):

        start = time.time()

        clip_path = Path(clip_path).resolve()

        whisper_json = Path(whisper_json).resolve()

        project = Path(project_folder).resolve()

        self.create_folders(project)

        cropped_video = (

            project /
            "cropped" /
            clip_name

        )

        ass_file = (

            project /
            "captions" /
            "captions.ass"

        )

        rendered_video = (

            project /
            "render" /
            clip_name

        )

        final_video = (

            project /
            "final" /
            clip_name

        )

        ##################################################

        self.smart_crop(

            clip_path,

            cropped_video

        )

        ##################################################

        self.create_ass(

            whisper_json,

            ass_file

        )

        ##################################################

        self.animate_subtitles(

            ass_file

        )

        ##################################################

        self.burn_video(

            cropped_video,

            ass_file,

            rendered_video

        )

        ##################################################

        self.merge_audio(

            clip_path,

            rendered_video,

            final_video

        )

        ##################################################

        self.cleanup(

            project

        )

        ##################################################

        elapsed = round(

            time.time() - start,

            2

        )

        print()
        print("=" * 70)
        print("RENDER COMPLETE")
        print("=" * 70)

        print("Output :", final_video)
        print("Time   :", elapsed, "seconds")

        return final_video


render_pipeline = RenderPipeline()