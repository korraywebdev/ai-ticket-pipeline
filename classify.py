import json, os
from anthropic import AnthropicVertex

MODEL = "claude-sonnet-5-6"
CATEGORIES = ("Billing", "Technical", "Other")
PRIORITIES = ("Low", "Medium", "High")
SYSTEM = f"""Classify the support ticket. Reply with only JSON with keys
"category" (one of {CATEGORIES}) and "priority" (one of {PRIORITIES})."""

client = AnthropicVertex(project_id=os.environ["GCP_PROJECT_ID"],
                         region="global", max_retries=5)

def validate(result):
    ok = result.get("category") in CATEGORIES and result.get("priority") in PRIORITIES
    return {"category": result.get("category"), "priority": result.get("priority"),
            "status": "OK" if ok else "NEEDS_REVIEW"}

def classify(ticket):
    if os.getenv("MOCK"):
        return validate({"category": "Other", "priority": "Low"})
    msg = client.messages.create(
        model=MODEL, max_tokens=1000, system=SYSTEM,
        messages=[{"role": "user", "content": ticket}])
    text = next((b.text for b in msg.content if b.type == "text"), "")
    try:
        return validate(json.loads(text[text.find("{"):text.rfind("}") + 1]))
    except ValueError:
        return validate({})
