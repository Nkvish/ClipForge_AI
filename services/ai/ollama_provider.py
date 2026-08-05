import os
import json
import requests

from dotenv import load_dotenv

from services.ai.base_provider import BaseProvider

load_dotenv()


class OllamaProvider(BaseProvider):

    def __init__(self):

        self.url = os.getenv(
            "OLLAMA_URL",
            "http://localhost:11434"
        )

        self.model = os.getenv(
            "OLLAMA_MODEL",
            "qwen3:8b"
        )

    @property
    def name(self):

        return "Ollama"

    def available(self):

        try:

            r = requests.get(
                f"{self.url}/api/tags",
                timeout=2
            )

            return r.status_code == 200

        except:

            return False

    def analyze(
        self,
        system_prompt,
        user_prompt
    ):

        payload = {

            "model": self.model,

            "stream": False,

            "format": "json",

            "messages": [

                {
                    "role": "system",
                    "content": system_prompt
                },

                {
                    "role": "user",
                    "content": user_prompt
                }

            ]

        }

        r = requests.post(

            f"{self.url}/api/chat",

            json=payload,

            timeout=300

        )

        r.raise_for_status()

        response = r.json()

        return json.loads(

            response["message"]["content"]

        )