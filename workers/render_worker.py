from pathlib import Path

from services.render.render_pipeline import render_pipeline


class RenderWorker:

    def process(
        self,
        project_id,
        clip_name
    ):

        project = Path("projects") / project_id

        clip = project / "clips" / clip_name

        whisper = project / "input" / "whisperx.json"

        return render_pipeline.process(

            clip,

            whisper,

            project,

            clip_name

        )


render_worker = RenderWorker()