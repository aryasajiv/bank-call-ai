from langchain_core.prompts import ChatPromptTemplate
from langchain_version.llm import llm

prompt = ChatPromptTemplate.from_template("""
You are a banking interaction quality evaluator.

Evaluate the AGENT performance in the conversation.

Return ONLY valid JSON.

Format:

{{
  "score": 0,
  "rating": "poor | average | good | excellent",
  "reason": "short explanation",
  "tags": ["clarity", "empathy", "resolution", "compliance"]
}}

Rules:
- Focus ONLY on agent behavior
- Be strict
- Penalize no resolution
- Do NOT include explanations outside JSON

Conversation:
{conversation}
""")

interaction_chain = prompt | llm