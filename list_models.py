import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

print("🔍 Available Gemini models for your API key:\n")

try:
    models = list(genai.list_models())
    for m in models:
        print("•", m.name)
except Exception as e:
    print("❌ Error listing models:\n", e)
