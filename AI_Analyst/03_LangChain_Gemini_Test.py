import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Retrieve Gemini configuration
api_key = os.getenv("GOOGLE_API_KEY")
model_name = os.getenv("GEMINI_MODEL")

try:
    # Initialize the language model
    llm = ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=0,
        max_retries=0
    )

    print(f"Selected model: {model_name}")
    print("Sending prompt to Gemini...\n")

    # Define our first prompt
    prompt = """
    You are an e-commerce business analyst.

    Explain the following three business metrics
    in simple language:

    1. Total Sales
    2. Total Profit
    3. Profit Margin

    Keep your response concise.
    """

    # Send prompt to Gemini
    response = llm.invoke(prompt)

    # Display AI response
    print("Gemini Response")
    print("-------------------------")
    print(response.text)

    print("\nLangChain-Gemini connection successful!")

except Exception as e:
    print(f"Gemini request failed: {e}")