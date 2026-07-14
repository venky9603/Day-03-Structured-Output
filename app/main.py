import re
import json
from jsonschema import validate, ValidationError

# Define your schema
schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer"},
        "email": {"type": "string", "format": "email"}
    },
    "required": ["name", "age", "email"]
}

def llm_call(prompt: str) -> str:
    """
    Simulated LLM call. Replace this with your actual LLM integration.
    """
    return """```json
    {
      "name": "John Doe",
      "age": 29,
      "email": "john@example.com"
    }
    ```"""

def clean_and_parse(raw_response: str):
    """
    Remove markdown fences and parse JSON safely.
    """
    cleaned = re.sub(r"```json|```", "", raw_response).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as e:
        return {"error": f"Invalid JSON returned by LLM: {e}"}

def main():
    prompt = "Generate structured output"
    raw_response = llm_call(prompt)

    parsed = clean_and_parse(raw_response)

    print("Raw Response:", raw_response)
    print("Parsed JSON:", parsed)

    # Validate against schema
    try:
        validate(instance=parsed, schema=schema)
        print("Validation: ✅ Passed")
    except ValidationError as e:
        print("Validation: ❌ Failed:", e.message)

if __name__ == "__main__":
    main()
