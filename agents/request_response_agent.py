import sys
import os
import json

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from llm import call_llm


def extract_request_response(conversation):

    system_prompt = """
You are a banking conversation analyzer.

Extract:
- customer request
- agent response
- whether request was fulfilled

Return ONLY valid JSON.
No markdown. No explanation.
"""


    messages = conversation.get("messages", [])

    text = "\n".join(
        f"{m['speaker']}: {m['text']}"
        for m in messages
    )


    prompt = f"""
Return JSON exactly in this format:

{{
  "conversation_id": {conversation.get('conversation_id')},
  "customer_request": "...",
  "agent_response": "..."
}}

CONVERSATION:
{text}
"""


    result = call_llm([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt}
    ])


    try:
        return json.loads(result)
    except:
        return {
            "conversation_id": conversation.get("conversation_id"),
            "customer_request": "unknown",
            "agent_response": "unknown"
        }