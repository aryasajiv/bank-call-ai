from langchain_core.prompts import ChatPromptTemplate
from langchain_version.llm import llm

prompt = ChatPromptTemplate.from_template("""
You are a banking conversation summarizer.

Write a short paragraph summarizing the conversation.

Rules:
- 3 to 5 lines max
- Include customer issue, agent action, final outcome
- Do not use bullet points
- Do not add opinions

Conversation:
{conversation}
""")

summary_chain = prompt | llm