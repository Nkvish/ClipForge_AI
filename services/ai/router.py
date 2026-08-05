import os
import time
from dotenv import load_dotenv

from services.ai.openai_provider import OpenAIProvider
from services.ai.gemini_provider import GeminiProvider
from services.ai.ollama_provider import OllamaProvider

load_dotenv()


class AIRouter:

    def __init__(self):

        self.mode = os.getenv(
            "AI_PROVIDER",
            "AUTO"
        ).upper()

        self.providers = {
            "OPENAI": OpenAIProvider(),
            "GEMINI": GeminiProvider(),
            "OLLAMA": OllamaProvider()
        }

        self.provider_order = [
            "OPENAI",
            "GEMINI",
            "OLLAMA"
        ]

        self.models = {
            "OPENAI": [
                "gpt-4.1-mini",
                "gpt-4o-mini"
            ],

            "GEMINI": [
                "gemini-2.5-flash",
                "gemini-2.5-pro"
            ],

            "OLLAMA": [
                "qwen3:8b",
                "llama3.1:8b",
                "mistral:7b"
            ]
        }

    def analyze(
        self,
        system_prompt,
        user_prompt
    ):

        errors = []

        providers = (
            [self.mode]
            if self.mode != "AUTO"
            else self.provider_order
        )

        for provider_name in providers:

            provider = self.providers[provider_name]

            if not provider.available():

                print(f"{provider.name} not available")

                continue

            for model in self.models[provider_name]:

                try:

                    print("=" * 60)
                    print(f"Trying {provider.name} -> {model}")
                    print("=" * 60)

                    provider.model = model

                    start = time.time()

                    result = provider.analyze(
                        system_prompt,
                        user_prompt
                    )

                    elapsed = round(
                        time.time() - start,
                        2
                    )

                    print(
                        f"SUCCESS {provider.name} ({model})"
                    )

                    return {

                        "provider": provider.name,

                        "model": model,

                        "elapsed": elapsed,

                        "result": result

                    }

                except Exception as ex:

                    print(
                        f"FAILED {provider.name} ({model})"
                    )

                    errors.append(

                        f"{provider.name} [{model}] : {str(ex)}"

                    )

        raise Exception(

            "\n\n".join(errors)

        )


ai_router = AIRouter()