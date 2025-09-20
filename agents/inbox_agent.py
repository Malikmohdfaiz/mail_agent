from services.llm_service import ask_llm
from utils.json_extractor import extract_json

def analyze_email(subject: str, body: str):
    prompt = f"""
You are an email assistant.
Analyze the email and summarize it.
Return ONLY valid JSON in this format:
{{
  "subject": "...",
  "body_summary": "..."
}}

Email to analyze:
Subject: {subject}
Body: {body}
"""

    response_text = ask_llm(prompt)
    analysis_json = extract_json(response_text)

    if not analysis_json:
        # fallback
        analysis_json = {
            "subject": f"Follow-up on {subject}",
            "body_summary": body
        }

    return analysis_json
