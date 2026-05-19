import sys
import os
import json
import time

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from llm import call_llm


def check_pci(conversation):

    system_prompt = """
You are a strict PCI (Payment Card Industry) compliance detection system.

Your job is to analyze banking conversations and detect sensitive payment information.

Sensitive PCI data includes:
- Full or partial card number
- CVV
- PIN (even partial or masked)
- OTP codes
- Expiry date when used for verification or payment

Rules:
- If ANY sensitive payment data is shared or requested, set pci_detected = true
- Phone numbers are NOT PCI sensitive
- If no payment credentials appear, set pci_detected = false
- Be strict and consistent

You must also provide a clear explanation in the reason field:
- If PCI is detected, mention exactly what triggered it
- If not detected, explain what sensitive data is missing

Output must be ONLY valid JSON.
No markdown.
No extra text.
"""

    text = "\n".join(
        f"{m['speaker']}: {m['text']}"
        for m in conversation["messages"]
    )

    prompt = f"""
Analyze the conversation and return PCI compliance result.

Return ONLY valid JSON in this format:

{{
  "conversation_id": {conversation['conversation_id']},
  "pci_detected": false,
  "risk_level": "LOW",
  "reason": "clear explanation in one sentence"
}}

INPUT:
{text}
"""

    for attempt in range(3):

        try:
            result = call_llm([
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ])

            if not result:
                raise Exception("Empty response")

            return json.loads(result)

        except Exception as e:
            print(f"PCI attempt {attempt + 1} failed: {e}")
            time.sleep(3)

    return {
        "conversation_id": conversation["conversation_id"],
        "pci_detected": False,
        "risk_level": "UNKNOWN",
        "reason": "failed_after_retries"
    }