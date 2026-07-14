from google import genai
from app.config import Config

# Configure Gemini client
client = genai.Client(api_key=Config.GEMINI_API_KEY)

def run_llm(prompt: str, model: str = Config.MODEL_NAME):
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )
    return response.text
