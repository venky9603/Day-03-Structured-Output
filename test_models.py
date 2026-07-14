from google import genai
from app.config import Config

client = genai.Client(api_key=Config.GEMINI_API_KEY)

# List all models available for your API key
for m in client.models.list():
    print(m.name)
