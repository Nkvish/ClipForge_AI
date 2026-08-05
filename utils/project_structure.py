from pathlib import Path


class ProjectStructure:

    FOLDERS = [

        "input",

        "ai",

        "clips",

        "captions",

        "output",

        "logs"

    ]

    def create(self, project_folder):

        project_folder = Path(project_folder)

        for folder in self.FOLDERS:

            (project_folder / folder).mkdir(

                parents=True,

                exist_ok=True

            )

        return project_folder


project_structure = ProjectStructure()