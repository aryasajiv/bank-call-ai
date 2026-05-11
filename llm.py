from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# -------------------------
# SAFE CHAT WRAPPER
# -------------------------
def call_llm(messages, model="llama-3.1-8b-instant"):
    res = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0
    )
    return res.choices[0].message.content.strip()


# -------------------------
# TRANSLATION
# -------------------------
def translate(text):

    prompt = f"""
Translate this Arabic banking conversation into English.

Formatting Rules:
- العميل = Customer
- الموظف = Agent

Output format MUST be:

Customer:
...

Agent:
...

Rules:
- Keep exact conversation order
- Preserve dialogue structure
- One message per line
- No summaries
- No explanations
- No extra text

Conversation:
{text}
"""

    return call_llm([
        {"role": "user", "content": prompt}
    ])
# -------------------------
# SUMMARY
# -------------------------
def summarize(text):

    prompt = f"""
You are a banking call summarization AI.

Create a SHORT executive summary of the conversation.

Return ONLY valid JSON:

{{
  "customer": [],
  "agent": []
}}

Rules:
- Keep summary SHORT
- Include ONLY important points
- Do NOT repeat full conversation
- Do NOT include greetings
- Do NOT include unnecessary details
- customer = main requests/questions
- agent = main actions/resolutions
- Maximum 4 bullet points each
- NO explanations
- ONLY JSON

Conversation:
{text}
"""

    return call_llm([
        {"role": "user", "content": prompt}
    ])
# -------------------------
# SCORE AGENT (STRICT JSON)
# -------------------------
def score_agent(text):
    prompt = f"""
You are a strict banking QA evaluator.

Score the agent from 0 to 10 based on:

1. professionalism:
- tone, politeness, structure

2. empathy:
- understanding customer concern
- reassurance

3. compliance:
- asks for sensitive data correctly
- follows banking safety rules

4. resolution_quality:
- did the agent clearly solve the issue?

SCORING RULES:
- 0 = very bad
- 5 = average
- 10 = excellent

Return ONLY valid JSON:

{{
  "professionalism": 0,
  "empathy": 0,
  "compliance": 0,
  "resolution_quality": 0
}}

Conversation:
{text}
"""
    return call_llm([{"role": "user", "content": prompt}])


# -------------------------
# CALL TYPE CLASSIFIER
# -------------------------
def classify_call(text):

    prompt = f"""
You are a banking AI classifier.

Classify the customer call into ONE category only.

Possible categories:
- Loan Inquiry
- Complaint
- Credit Card Issue
- Account Verification
- Payment Problem
- Fraud Report
- General Inquiry
- Technical Support
- Mortgage Inquiry
- Account Update

Return ONLY the category name.
No explanation.

Conversation:
{text}
"""

    return call_llm([
        {"role": "user", "content": prompt}
    ])
def analyze_call(text):

    prompt = f"""
You are a banking call analysis AI.

Analyze this banking conversation and return ONLY valid JSON.

Return format:

{{
  "call_type": "",
  "summary": {{
    "customer": [],
    "agent": []
  }},
  "score": {{
    "professionalism": 0,
    "empathy": 0,
    "compliance": 0,
    "resolution_quality": 0
  }},
  "customer_request": "",
  "agent_resolution": ""
}}

Rules:
- Summary must be SHORT
- Include only important points
- customer_request = main customer issue/request
- agent_resolution = final solution given
- Scores must be from 0-10
- Return ONLY JSON
- No explanation

Conversation:
{text}
"""

    return call_llm([
        {"role": "user", "content": prompt}
    ])
# -------------------------
# INTENT + RESOLUTION
# -------------------------
def extract_intent_and_resolution(text):
    prompt = f"""
Return ONLY valid JSON. No explanation.

{{
  "customer_request": "",
  "agent_resolution": ""
}}

Text:
{text}
"""
    return call_llm([{"role": "user", "content": prompt}])