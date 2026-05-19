import sys
import os
import json
import time

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from llm import call_llm


def summarize_call(conversation):

    system_prompt = """
You are a banking call summarization engine.

Your job:
- Summarize translated banking conversations into structured internal reports

STRICT RULES:
- Output ONLY valid JSON
- No markdown
- No explanations
- No extra text
- Be concise, factual, professional
"""


    # -----------------------------
    # FIX INPUT SAFETY
    # -----------------------------
    if isinstance(conversation, list):
        conversation = conversation[0]

    if not isinstance(conversation, dict):
        return {
            "conversation_id": None,
            "summary": "Invalid input format",
            "error": "not_a_dict"
        }


    messages = conversation.get("messages", [])

    # If messages missing → return safe error instead of crashing
    if not messages:
        return {
            "conversation_id": conversation.get("conversation_id"),
            "summary": "No messages found in conversation (pipeline issue)",
            "error": "missing_messages"
        }


    # -----------------------------
    # BUILD TEXT
    # -----------------------------
    text = "\n".join(
        f"{m.get('speaker', 'Unknown')}: {m.get('text', '')}"
        for m in messages
    )


    # -----------------------------
    # PROMPT
    # -----------------------------
    user_prompt = f"""
Create a structured summary of this banking call.

Return EXACT JSON ONLY:

{{
  "conversation_id": {conversation.get('conversation_id')},
  "topic": "short topic (e.g. housing loan inquiry)",
  "summary": "2-4 sentence professional summary",
  "key_points": [
    "key point 1",
    "key point 2",
    "key point 3"
  ],
  "outcome": "resolved / pending / info provided"
}}

INPUT:
{text}
"""


    # -----------------------------
    # LLM CALL WITH RETRY
    # -----------------------------
    for attempt in range(3):
        try:
            result = call_llm([
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ])

            if not result:
                raise Exception("Empty LLM response")

            return json.loads(result)

        except Exception as e:
            print(f"[Summary Agent] Attempt {attempt + 1} failed: {e}")
            time.sleep(2)


    # -----------------------------
    # FINAL FALLBACK
    # -----------------------------
    return {
        "conversation_id": conversation.get("conversation_id"),
        "topic": "unknown",
        "summary": "Failed to generate summary after retries",
        "key_points": [],
        "outcome": "error"
    }