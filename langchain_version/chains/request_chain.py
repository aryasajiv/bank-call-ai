from langchain_core.prompts import ChatPromptTemplate
from langchain_version.llm import llm

prompt = ChatPromptTemplate.from_template("""
You are a banking conversation analyst.

Extract:

1. MAIN customer request (what the customer wants initially)
2. FINAL OUTCOME (what actually happened at the end of the conversation)

IMPORTANT RULES:
- FINAL OUTCOME must summarize the full resolution
- Do NOT copy the last sentence blindly
- Combine all agent decisions into one meaningful outcome
- Be specific and factual

Return format:

Request: <customer request>
Response: <final outcome summary>

CONVERSATION:
{conversation}
""")

request_chain = prompt | llm