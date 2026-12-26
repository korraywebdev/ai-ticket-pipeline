import json, os
from anthropic import AnthropicVertex

client = AnthropicVertex(project_id=os.environ["GCP_PROJECT_ID"], region="global")

SYSTEM = """Classify the support ticket. Reply with only JSON:
{"category": "Billing|Technical|Other", "priority": "Low|Medium|High"}"""

def classify(ticket: str) -> dict:
    if os.getenv("MOCK"):
        return {"category": "Other", "priority": "Low"}
    msg = client.messages.create(
        model="claude-sonnet-5-6",
        max_tokens=1000,
        system=SYSTEM,
        messages=[{"role": "user", "content": ticket}],
    )
    text = next(b.text for b in msg.content if b.type == "text")
    return json.loads(text[text.find("{"):text.rfind("}") + 1])

tickets = [
    "I was charged twice this month.",
    "The app crashes when I upload a file.",
    "I paid for premium but the features are still locked.",
]
for t in tickets:
    print(t, "->", classify(t))
