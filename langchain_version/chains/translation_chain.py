from langchain_core.prompts import ChatPromptTemplate
from langchain_version.llm import llm

prompt = ChatPromptTemplate.from_template("""
Translate the following Arabic banking conversation into English.

Conversation:
{conversation}
""")

translation_chain = prompt | llm