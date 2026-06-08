import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

from prompt import build_prompt
from parser import ReviewAnalysis

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Please add it to your .env file."
    )

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    generation_config={
        "temperature": 0.2,
        "max_output_tokens": 1000
    }
)

def analyze_review(review: str) -> ReviewAnalysis:
    if not review.strip():
        raise ValueError("Review cannot be empty.")

    raw = model.generate_content(
        build_prompt(review)
    ).text.strip()

    if raw.startswith("```"):
        raw = raw.split("```")[1].removeprefix("json").strip()

    return ReviewAnalysis(**json.loads(raw))