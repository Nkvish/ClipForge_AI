import os
import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


class OpenAIService:

    def analyze_transcript(self, transcript):

        prompt = Path(
            "prompts/viral_prompt.txt"
        ).read_text(encoding="utf-8")

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            temperature=0.3,
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": prompt
                },
                {
                    "role": "user",
                    "content": transcript
                }
            ]
        )

        return json.loads(
            response.choices[0].message.content
        )


openai_service = OpenAIService()