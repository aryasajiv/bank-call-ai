import sys, os, json
sys.path.append(os.path.dirname(os.path.dirname(__file__)))


from llm import call_llm




def translate(convo, conversation_id):


    system_prompt = """
You are a strict translation engine for banking conversations.


Your job is to translate Arabic text into English.


Rules:
- Translate EACH message individually
- Do NOT skip any message
- Do NOT merge messages
- Keep order exactly the same
- Output ONLY valid JSON
- No explanation
- No markdown
- No extra text
"""


    prompt = f"""
Translate this Arabic banking conversation into English.


Return ONLY valid JSON.


FORMAT:
{{
  "conversation_id": {conversation_id},
  "messages": [
    {{
      "speaker": "Customer",
      "text": "..."
    }},
    {{
      "speaker": "Agent",
      "text": "..."
    }}
  ]
}}


RULES:
- No extra text
- No explanation
- No markdown
- Keep order exact


INPUT:
{convo}
"""


    result = call_llm([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt}
    ])


    try:
        return json.loads(result)
    except:
        return {
            "conversation_id": conversation_id,
            "messages": [],
            "error": "invalid_json"
        }

