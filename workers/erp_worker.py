# from pathlib import Path
# from datetime import datetime
# from workers.transcript_worker import transcript_worker
# from services.google_sheet import sheet
# from config import GOOGLE_SHEET_ID, GOOGLE_SHEET_TAB
# from workers.youtube_worker import youtube_worker
# from utils.project_structure import project_structure

# PROJECT_FOLDER = Path("projects")


# class ERPWorker:

#     def process(self):

#         rows = sheet.read_all(
#             GOOGLE_SHEET_ID,
#             GOOGLE_SHEET_TAB
#         )

#         print("=" * 60)
#         print(f"Rows found: {len(rows)}")

#         for index, row in enumerate(rows, start=2):

#             print(f"\nProcessing Row {index}")
#             print(row)

#             status = str(row.get("Status", "")).strip().upper()

#             print("Status =", repr(status))

#             if status != "NEW":
#                 print(f"Skipping row {index} because Status='{status}'")
#                 continue

#             print("FOUND NEW VIDEO")

#             # Generate Project ID
#             project_id = f"PRJ{index-1:06d}"

#             # Create local project folder
#             folder = PROJECT_FOLDER / project_id
#             project_structure.create(folder)

#             print(f"Created folder: {folder}")

#             # -----------------------------
#             # Download YouTube Metadata
#             # -----------------------------
#             print("Downloading YouTube metadata...")

#             metadata = youtube_worker.process(row["YouTube_URL"],folder)

            

#             print("Metadata downloaded")
#             print("Title :", metadata["title"])
#             print("Channel :", metadata["channel"])

#             # -----------------------------
#             # Update Google Sheet
#             # -----------------------------
#             sheet.update_cells(
#                 GOOGLE_SHEET_ID,
#                 GOOGLE_SHEET_TAB,
#                 index,
#                 {
#                     2: project_id,
#                     4: "PROCESSING",
#                     5: metadata["title"],
#                     6: metadata["channel"],
#                     7: metadata["duration"],
#                     8: metadata["views"],
#                     9: metadata["likes"],
#                     10: metadata["upload_date"],
#                     15: "Ethan",
#                     17: datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#                 }
#             )

#             print("Google Sheet updated")
#             transcript_worker.process(row["YouTube_URL"],folder)
            

#             print(f"{project_id} completed")


# erp_worker = ERPWorker()


import traceback
from pathlib import Path
from datetime import datetime

from config import GOOGLE_SHEET_ID, GOOGLE_SHEET_TAB
from services.google_sheet import sheet

from workers.youtube_worker import youtube_worker
from workers.analysis_worker import analysis_worker
from workers.video_worker import video_worker
from workers.clip_worker import clip_worker
from workers.caption_worker import caption_worker
from workers.viral_caption_worker import viral_caption_worker
from workers.publish_worker import publish_worker


PROJECT_FOLDER = Path("projects")


class ERPWorker:

    def process(self):

        rows = sheet.read_all(
            GOOGLE_SHEET_ID,
            GOOGLE_SHEET_TAB
        )

        print("=" * 60)
        print(f"Rows found: {len(rows)}")

        for row_index, row in enumerate(rows, start=2):

            print()
            print("=" * 60)
            print(f"Processing Row {row_index}")
            print("=" * 60)

            status = str(
                row.get("Status", "")
            ).strip().upper()

            print(f"Status = '{status}'")

            if status != "NEW":
                print(
                    f"Skipping row {row_index} "
                    f"because Status='{status}'"
                )
                continue

            youtube_url = str(
                row.get("YouTube_URL", "")
            ).strip()

            if not youtube_url:
                print("Missing YouTube URL")

                self._update_failed(
                    row_index,
                    "Missing YouTube_URL"
                )

                continue

            project_id = str(
                row.get("ProjectID", "")
            ).strip()

            if not project_id:
                project_id = f"PRJ{row_index - 1:06d}"

            project_folder = PROJECT_FOLDER / project_id

            try:

                print("Starting ClipForge pipeline...")

                project_folder.mkdir(
                    parents=True,
                    exist_ok=True
                )

                self._update_processing(
                    row_index,
                    project_id
                )

                print()
                print("STEP 1: YouTube metadata and transcript")

                youtube_worker.process(
                    youtube_url,project_folder
                    
                )

                print()
                print("STEP 2: AI clip analysis")

                analysis_worker.process(
                    project_folder
                )

                print()
                print("STEP 3: Download source video")

                video_worker.process(
                    youtube_url,project_folder
                )

                print()
                print("STEP 4: Create clips and vertical Shorts")

                clip_worker.process(
                    project_folder
                )

                print()
                print("STEP 5: Create standard captions")

                caption_worker.process(
                    project_folder
                )

                print()
                print("STEP 6: Create viral captions")

                viral_caption_worker.process(
                    project_folder
                )

                print()
                print("STEP 7: Create publishing package")

                publish_worker.process(
                    project_folder
                )

                self._update_completed(
                    row_index,
                    project_id
                )

                print()
                print("=" * 60)
                print(f"{project_id} COMPLETED")
                print("=" * 60)

            except Exception as error:

                error_message = str(error)

                print()
                print("=" * 60)
                print(f"{project_id} FAILED")
                print(error_message)
                print("=" * 60)

                traceback.print_exc()

                self._update_failed(
                    row_index,
                    error_message
                )

    def _update_processing(
        self,
        row_index,
        project_id
    ):

        now = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        sheet.update_cells(
            GOOGLE_SHEET_ID,
            GOOGLE_SHEET_TAB,
            row_index,
            {
                2: project_id,      # ProjectID
                4: "PROCESSING",   # Status
                15: "ERP Worker",  # CurrentAgent
                17: now,           # CreatedAt
                18: now,           # UpdatedAt
                19: ""             # Error
            }
        )

        print("Google Sheet updated: PROCESSING")

    def _update_completed(
        self,
        row_index,
        project_id
    ):

        now = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        final_video = (
            PROJECT_FOLDER
            / project_id
            / "output"
            / "short_001_viral.mp4"
        )

        publish_file = (
            PROJECT_FOLDER
            / project_id
            / "publish"
            / "short_001_publish.json"
        )

        sheet.update_cells(
            GOOGLE_SHEET_ID,
            GOOGLE_SHEET_TAB,
            row_index,
            {
                4: "COMPLETED",            # Status
                15: "Completed",           # CurrentAgent
                16: "APPROVAL_PENDING",    # CEOStatus
                18: now,                   # UpdatedAt
                19: ""                     # Error
            }
        )

        print("Google Sheet updated: COMPLETED")
        print(f"Final video: {final_video}")
        print(f"Publish package: {publish_file}")

    def _update_failed(
        self,
        row_index,
        error_message
    ):

        now = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        error_message = error_message[:45000]

        sheet.update_cells(
            GOOGLE_SHEET_ID,
            GOOGLE_SHEET_TAB,
            row_index,
            {
                4: "FAILED",        # Status
                15: "ERP Worker",   # CurrentAgent
                18: now,            # UpdatedAt
                19: error_message   # Error
            }
        )

        print("Google Sheet updated: FAILED")


erp_worker = ERPWorker()