import time
from langchain_version.chains.translation_chain import translation_chain
from langchain_version.chains.pci_chain import pci_chain
from langchain_version.chains.request_chain import request_chain
from langchain_version.chains.summary_chain import summary_chain
from langchain_version.chains.interaction_chain import interaction_chain

# Load file
with open("input_arabic.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Split conversations
conversations = [c.strip() for c in text.split("---") if c.strip()]

# Process each conversation
for i, convo in enumerate(conversations, start=1):

    print("\n====================")
    print(f"Conversation {i}")

    try:
        # 1. Translate
        translated = translation_chain.invoke({
            "conversation": convo
        })

        # 2. PCI check
        pci_result = pci_chain.invoke({
            "conversation": translated.content
        })

        # 3. Request/Response agent
        request_result = request_chain.invoke({
            "conversation": translated.content
        })

        # Output
        print("\nTRANSLATION:")
        print(translated.content)

        print("\nREQUEST / RESPONSE:")
        print(request_result.content)

        print("\nPCI RESULT:")
        print(pci_result.content)

        summary = summary_chain.invoke({
            "conversation": translated.content
        })

        print("\nSUMMARY:")
        print(summary.content)

        interaction_result = interaction_chain.invoke({
            "conversation": translated.content
        })

        print("\nINTERACTION SCORE:")
        print(interaction_result.content)

        time.sleep(2)  # avoid rate limit

    except Exception as e:
        print("ERROR:", e)
        time.sleep(5)
        continue



