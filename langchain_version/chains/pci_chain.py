from langchain_core.prompts import ChatPromptTemplate
from langchain_version.llm import llm

prompt = ChatPromptTemplate.from_template("""
You are a PCI compliance detection system for banking conversations.

Analyze the conversation and return ONLY valid JSON.

Output format:

{{
  "pci_detected": true,
  "risk_level": "low",
  "reason": "short explanation"
}}

RULES:
- Return ONLY JSON.
- Do NOT add extra text.
- Masked phone numbers such as 58XXXXXX21 are NOT PCI.
- Only detect actual card numbers, CVV, expiry dates, IBANs, or bank account numbers.
- If no PCI data is found, set pci_detected to false.

CONVERSATION:
{conversation}
""")

pci_chain = prompt | llm