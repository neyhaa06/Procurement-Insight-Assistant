
import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def get_gemini_client():
    """Create Gemini client when an API call is needed."""
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing from .env")

    return genai.Client(api_key=api_key)


def interpret_question(question):
    """Convert a natural-language question into a structured query."""

    client = get_gemini_client()

    prompt = f"""
You are a procurement data assistant.

Convert the user's question into JSON.

Supported operations:
1. filter_suppliers
2. expiring_contracts
3. top_suppliers_by_price

Available filters:
- region
- category
- min_risk
- max_risk
- months
- limit

Rules:
- Return JSON only.
- Do not answer the question.
- Use null for filters that are not requested.
- Use filter_suppliers for supplier searches.
- Use expiring_contracts for contract expiry questions.
- Use top_suppliers_by_price for price comparisons.
- If the question cannot be answered using these operations,
  use operation "unsupported".

Example:
Question: Show high risk suppliers in APAC with risk above 7.

JSON:
{{"operation":"filter_suppliers","region":"APAC",
"category":null,"min_risk":7,"max_risk":null,
"months":null,"limit":null}}

User question: {question}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)


def generate_answer(question, records, metadata=None):
    """Generate an answer using retrieved supplier records."""

    if not records:
        return "No matching supplier records were found in the dataset."

    client = get_gemini_client()

    prompt = f"""
You are a careful procurement insight assistant.

Answer the user's question using ONLY the supplier records below.

Rules:
- Never invent supplier information.
- Mention supplier names and relevant values.
- Cite every supplier using its source_row.
- If data is missing, clearly mention it.
- Do not claim historical price trends because the dataset
  contains only one price_index per supplier.
- If the records do not support a conclusion, say so.

User question:
{question}

Retrieved supplier records:
{json.dumps(records, default=str, indent=2)}

Metadata:
{json.dumps(metadata or {}, default=str, indent=2)}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text
