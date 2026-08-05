import os
import json

from dotenv import load_dotenv
from openai import OpenAI

from services.ai.base_provider import BaseProvider

load_dotenv()


class OpenAIProvider(BaseProvider):

    def __init__(self):

        self.api_key = os.getenv("OPENAI_API_KEY")

        if self.api_key:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None

    @property
    def name(self):
        return "OpenAI"

    def available(self):

        return self.client is not None

    def analyze(self, system_prompt, user_prompt):

        response = self.client.chat.completions.create(

            model=self.model,

            temperature=0.3,

            response_format={
                "type": "json_object"
            },

            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        )

        return json.loads(
            response.choices[0].message.content
        )