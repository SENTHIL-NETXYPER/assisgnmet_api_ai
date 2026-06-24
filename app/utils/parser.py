import json
import re
from typing import Any, Dict

def parse_json_response(raw_response: str) -> Dict[str, Any]:
    """
    Cleans and parses a JSON string response from the LLM,
    handling markdown code blocks if present.
    """
    cleaned = raw_response.strip()
    
    # Check for markdown code blocks (e.g., ```json ... ``` or ``` ... ```)
    pattern = r"^```(?:json)?\s*([\s\S]*?)\s*```$"
    match = re.match(pattern, cleaned)
    if match:
        cleaned = match.group(1).strip()
        
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as e:
        # Fallback: Extract everything between the first '{' and the last '}'
        start_idx = cleaned.find('{')
        end_idx = cleaned.rfind('}')
        if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
            try:
                return json.loads(cleaned[start_idx:end_idx + 1])
            except json.JSONDecodeError:
                pass
        raise ValueError(f"Failed to parse response as valid JSON. Raw response: {raw_response}") from e
