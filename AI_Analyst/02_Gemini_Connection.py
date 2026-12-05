import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Retrieve Gemini API key
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Google API key not found in .env file")

try:
    # Initialize Gemini client
    client = genai.Client(api_key=api_key)

    print("Checking available Gemini models...\n")

    # Retrieve available text generation models
    for model in client.models.list():
        if "generateContent" in (model.supported_actions or []):
            print(model.name)

    print("\nModel discovery completed successfully!")

except Exception as e:
    print(f"Gemini connection failed: {e}")