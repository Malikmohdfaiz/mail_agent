import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()
HF_API_TOKEN = os.getenv("HF_API_TOKEN")

HF_API_URL ="https://api-inference.huggingface.co/models/tiiuae/falcon-7b-instruct"



def ask_llm(prompt: str) -> str:
    """
    Calls Hugging Face Inference API and returns the text output.
    Handles errors and model loading.
    """
    headers = {"Authorization": f"Bearer {HF_API_TOKEN}"}
    payload = {"inputs": prompt, "options": {"wait_for_model": True}}

    try:
        response = requests.post(HF_API_URL, headers=headers, json=payload, timeout=120)
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        return '{"subject":"Error","body":"LLM request failed"}'

    if response.status_code != 200:
        print("Error from Hugging Face API:", response.text)
        return '{"subject":"Error","body":"LLM API returned error"}'

    try:
        data = response.json()
        # HF returns list of dicts with "generated_text"
        if isinstance(data, list) and "generated_text" in data[0]:
            return data[0]["generated_text"]
        elif isinstance(data, dict) and "generated_text" in data:
            return data["generated_text"]
        else:
            return json.dumps({"subject": "Error", "body": prompt})
    except Exception as e:
        print("Failed to parse LLM response:", e)
        return json.dumps({"subject": "Error", "body": prompt})
