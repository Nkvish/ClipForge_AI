
import json
from pathlib import Path

from services.ai.router import ai_router


class PublishWorker:

    def process(self, project_folder):

        project_folder = Path(project_folder)

        clips_file = project_folder / "ai" / "clips.json"

        # Supports both old and new project structures.
        metadata_file = project_folder / "metadata.json"

        if not metadata_file.exists():
            metadata_file = project_folder / "input" / "metadata.json"

        transcript_file = project_folder / "transcript.txt"

        if not transcript_file.exists():
            transcript_file = project_folder / "input" / "transcript.txt"

        publish_folder = project_folder / "publish"
        publish_folder.mkdir(parents=True, exist_ok=True)

        if not clips_file.exists():
            raise FileNotFoundError(
                f"Missing AI clips file: {clips_file}"
            )

        if not metadata_file.exists():
            raise FileNotFoundError(
                "Metadata file not found. Checked:\n"
                f"1. {project_folder / 'metadata.json'}\n"
                f"2. {project_folder / 'input' / 'metadata.json'}"
            )

        if not transcript_file.exists():
            raise FileNotFoundError(
                "Transcript file not found. Checked:\n"
                f"1. {project_folder / 'transcript.txt'}\n"
                f"2. {project_folder / 'input' / 'transcript.txt'}"
            )

        with open(clips_file, "r", encoding="utf-8") as f:
            clips_data = json.load(f)

        with open(metadata_file, "r", encoding="utf-8") as f:
            metadata = json.load(f)

        transcript = transcript_file.read_text(
            encoding="utf-8"
        )

        clips = clips_data.get("clips", [])

        if not clips:
            raise ValueError("No clips found in clips.json")

        print("=" * 60)
        print("PUBLISH PACKAGE GENERATION")
        print("=" * 60)
        print(f"Metadata: {metadata_file}")
        print(f"Transcript: {transcript_file}")

        created_files = []

        for index, clip in enumerate(clips, start=1):

            print("-" * 60)
            print(f"Creating publishing package for Short {index}")

            clip_title = clip.get("title", "")
            clip_hook = clip.get("hook", "")
            clip_start = clip.get("start", "")
            clip_end = clip.get("end", "")

            prompt = f"""
Create a social-media publishing package for one short-form video.

SOURCE VIDEO TITLE:
{metadata.get("title", "")}

SOURCE CHANNEL:
{metadata.get("channel", "")}

CLIP TITLE:
{clip_title}

CLIP HOOK:
{clip_hook}

CLIP TIME RANGE:
{clip_start} to {clip_end} seconds

SOURCE TRANSCRIPT:
{transcript[:6000]}

Return ONLY valid JSON in exactly this format:

{{
  "short_title_options": [
    "title 1",
    "title 2",
    "title 3",
    "title 4",
    "title 5"
  ],
  "youtube_shorts": {{
    "title": "",
    "description": "",
    "hashtags": ["", "", "", "", ""]
  }},
  "tiktok": {{
    "caption": "",
    "hashtags": ["", "", "", "", ""]
  }},
  "instagram_reels": {{
    "caption": "",
    "hashtags": ["", "", "", "", ""]
  }},
  "thumbnail": {{
    "text_options": [
      "",
      "",
      ""
    ]
  }},
  "pinned_comment": ""
}}

Rules:
- Use engaging but truthful language.
- Do not invent facts not supported by the transcript.
- Keep titles under 70 characters.
- Keep thumbnail text under 6 words.
- Use relevant hashtags only.
- Do not include markdown.
"""

            response = ai_router.analyze(
                "You are a viral short-form content strategist. Return valid JSON only.",
                prompt
            )

            result = response["result"]

            output_file = (
                publish_folder
                / f"short_{index:03d}_publish.json"
            )

            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(
                    result,
                    f,
                    indent=4,
                    ensure_ascii=False
                )

            created_files.append(output_file)

            print(f"Saved publishing package: {output_file}")
            print(
                f"AI Provider: {response.get('provider', 'Unknown')}"
            )

        print("=" * 60)
        print(f"Publishing packages created: {len(created_files)}")

        return created_files


publish_worker = PublishWorker()

