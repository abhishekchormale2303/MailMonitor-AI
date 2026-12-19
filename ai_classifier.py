
import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)


def classify_email(subject, body):

    prompt = f"""
    Analyze this email and return only valid JSON.

    Email Subject: {subject}
    Email Body: {body[:5000]}

    Classify into exactly one category:
    Internship, Job, Interview, Selection, Rejection, Other.

    Extract:
    - category
    - company
    - role
    - deadline
    - summary
    - priority (High, Medium, Low)

    If information is missing, use null.

    Return JSON in this format:
    {{
        "category": "",
        "company": null,
        "role": null,
        "deadline": null,
        "summary": "",
        "priority": "Medium"
    }}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    try:
        return json.loads(response.text)
    except (json.JSONDecodeError, TypeError):
        return {
            "category": "Other",
            "company": None,
            "role": None,
            "deadline": None,
            "summary": "Could not classify this email.",
            "priority": "Low"
        }
