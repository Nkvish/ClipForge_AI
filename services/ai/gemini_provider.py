import os
import json

from dotenv import load_dotenv
import google.generativeai as genai

from services.ai.base_provider import BaseProvider

load_dotenv()


class GeminiProvider(BaseProvider):

    def __init__(self):

        self.api_key = os.getenv("GEMINI_API_KEY")

        self.model = "gemini-2.5-flash"

        if self.api_key:

            genai.configure(api_key=self.api_key)

        else:

            self.api_key = None

    @property
    def name(self):

        return "Gemini"

    def available(self):

        return self.api_key is not None

    def analyze(
        self,
        system_prompt,
        user_prompt
    ):

        model = genai.GenerativeModel(
            self.model
        )

        prompt = f"""
SYSTEM
--------------------
{system_prompt}

USER
--------------------
{user_prompt}

IMPORTANT

Return ONLY valid JSON.
Do not use markdown.
Do not wrap in ```json.
"""

        response = model.generate_content(
            prompt
        )

        text = response.text.strip()

        if text.startswith("```json"):
            text = text.replace("```json", "").replace("```", "").strip()

        elif text.startswith("```"):
            text = text.replace("```", "").strip()

        return json.loads(text)