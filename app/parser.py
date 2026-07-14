import json

def parse_response(response: str):
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON returned by LLM"}
