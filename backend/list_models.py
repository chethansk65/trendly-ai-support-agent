from google import genai
from app.config import GOOGLE_API_KEY

client = genai.Client(api_key=GOOGLE_API_KEY)

for model in client.models.list():
    try:
        methods = getattr(model, "supported_actions", None) or getattr(model, "supported_generation_methods", [])
        if "generateContent" in methods:
            print(model.name)
            print(methods)
            print("-" * 50)
    except Exception:
        pass