import os

import google.generativeai as genai
from dotenv import load_dotenv

# Reads GOOGLE_API_KEY from the environment or a local .env file (see .env.example).
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise SystemExit("GOOGLE_API_KEY is not set. Add it to a .env file (see .env.example).")

genai.configure(api_key=GOOGLE_API_KEY)

print("--- CHECKING AVAILABLE MODELS ---")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"Found: {m.name}")
except Exception as e:
    print(f"Error: {e}")
