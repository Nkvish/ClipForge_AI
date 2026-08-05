from services.ai.gemini_provider import GeminiProvider

provider = GeminiProvider()

print(provider.available())

result = provider.analyze(

    "Return JSON only",

    "Return {'hello':'world'}"

)

print(result)