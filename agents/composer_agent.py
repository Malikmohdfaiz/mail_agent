from services.llm_service import ask_llm
from utils.json_extractor import extract_json

def compose_email(message: str, recipient: str):
    prompt = f"""
You are an email assistant.
Write a professional email to {recipient} saying: {message}.
Return ONLY valid JSON in this format:
{{
  "subject": "...",
  "body": "..."
}}
Do not include any extra text or explanation, only JSON.
"""

    response_text = ask_llm(prompt)
    email_json = extract_json(response_text)

    if not email_json:
        # fallback
        email_json = {
            "subject": f"Follow-up on {message[:20]}",
            "body": message
        }

    return email_json
