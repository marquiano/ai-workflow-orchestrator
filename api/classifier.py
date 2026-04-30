import json
from api.llm import get_llm
from api.utils import estimate_openai_cost

def classify_text(text: str) -> dict:
    llm = get_llm()
    prompt = f"""
You are an AI operations classifier.

Analyze the input below and return ONLY valid JSON with this structure:

{{
  "category": "technical_issue|billing|sales|general|urgent",
  "priority": "low|medium|high",
  "summary": "...",
  "recommended_action": "...",
  "confidence": 0.0
}}

Rules:
- Use high priority for urgent complaints, outages, legal risks, security incidents, or executive escalations.
- Use medium priority for issues requiring human review.
- Use low priority for informational or general requests.

Input:
{text}
"""
    response = llm.invoke(prompt)
    raw = response.content if hasattr(response, "content") else str(response)

    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        parsed = {
            "category": "general",
            "priority": "medium",
            "summary": raw,
            "recommended_action": "Manual review required due to invalid JSON response.",
            "confidence": 0.5
        }

    parsed["estimated_cost_usd"] = estimate_openai_cost(prompt, raw)
    return parsed
