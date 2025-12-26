from openai import OpenAI, BadRequestError, RateLimitError
import json
import os
import re

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def fetch_all_schemes_from_ai():
    """
    ⚠️ WARNING:
    This function is NOT reliable for latest govt schemes.
    Use ONLY for testing or demo purposes.
    """

    prompt = """
    Return ONLY valid JSON.
    No markdown.
    No explanation.
    If unsure, return [].

    Schema:
    [
      {
        "scheme_code": "string",
        "scheme_name": "string",
        "ministry": "string",
        "benefits": "string",
        "eligibility": "string",
        "application_process": "string",
        "official_url": "string",
        "scheme_type": "Central|State",
        "state_name": null,
        "category": "string"
      }
    ]
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            max_tokens=600
        )
    except (BadRequestError, RateLimitError) as e:
        print("OpenAI error:", e)
        return []

    raw = response.choices[0].message.content.strip()

    # ✅ SAFER markdown removal
    raw = re.sub(r"```json\s*|\s*```", "", raw).strip()

    try:
        data = json.loads(raw)
        return data if isinstance(data, list) else []
    except Exception as e:
        print("JSON PARSE ERROR:", e)
        print("RAW RESPONSE:", raw)
        return []