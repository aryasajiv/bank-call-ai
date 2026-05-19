import sys
import os
import json
import time

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from llm import call_llm


def score_interaction(conversation, pci_result=None):

    system_prompt = """
You are a banking call quality evaluator.

Return ONLY valid JSON. No markdown. No explanation.
"""


    if isinstance(conversation, list):
        conversation = conversation[0]

    if not isinstance(conversation, dict):
        return {
            "conversation_id": None,
            "interaction_score": 0,
            "agent_score": 0,
            "customer_satisfaction": "unknown",
            "resolution_status": "error",
            "compliance_score": 0,
            "reason": "invalid_input"
        }


    messages = conversation.get("messages", [])

    if not messages:
        return {
            "conversation_id": conversation.get("conversation_id"),
            "interaction_score": 0,
            "agent_score": 0,
            "customer_satisfaction": "low",
            "resolution_status": "unresolved",
            "compliance_score": 0,
            "reason": "missing_messages"
        }


    text = "\n".join(
        f"{m.get('speaker')}: {m.get('text')}"
        for m in messages
    )


    pci_detected = False
    risk_level = "LOW"

    if pci_result:
        pci_detected = pci_result.get("pci_detected", False)
        risk_level = pci_result.get("risk_level", "LOW")


    user_prompt = f"""
PCI:
- detected: {pci_detected}
- risk: {risk_level}

Return JSON:
{{
  "conversation_id": {conversation.get('conversation_id')},
  "interaction_score": 0-100,
  "agent_score": 0-100,
  "customer_satisfaction": "low | medium | high",
  "resolution_status": "resolved | pending | unresolved",
  "compliance_score": 0-100,
  "reason": "short explanation"
}}

CONVERSATION:
{text}
"""


    for attempt in range(3):
        try:
            result = call_llm([
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ])

            return json.loads(result)

        except Exception as e:
            print(f"Attempt {attempt+1} failed: {e}")
            time.sleep(2)


    return {
        "conversation_id": conversation.get("conversation_id"),
        "interaction_score": 0,
        "agent_score": 0,
        "customer_satisfaction": "unknown",
        "resolution_status": "error",
        "compliance_score": 0,
        "reason": "failed_after_retries"
    }