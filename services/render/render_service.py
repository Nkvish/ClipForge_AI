from workers.render_worker import render_worker


class RenderService:

    def render(
        self,
        project_id,
        clip_name
    ):

        print("=" * 70)
        print("RENDER SERVICE")
        print("=" * 70)

        return render_worker.process(
            project_id,
            clip_name
        )


render_service = RenderService()