import json
import re

def extract_json(text: str):
    """
    Extracts first JSON object from messy text using regex.
    Returns dict or empty dict if fail.
    """
    try:
        # Find {...} in text
        match = re.search(r'{.*}', text, re.DOTALL)
        if match:
            return json.loads(match.group())
    except json.JSONDecodeError:
        pass
    return {}
