from services.ai.router import ai_router

response = ai_router.analyze(

    "Return JSON only",

    "Return {'hello':'world'}"

)

print("\nProvider Used:")

print(response["provider"])

print("\nResult:")

print(response["result"])