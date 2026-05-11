from pipeline import process_call
import json

# -------------------------
# READ TEXT FILE
# -------------------------
with open("sample_call.txt", "r", encoding="utf-8") as file:
    raw_text = file.read()

# -------------------------
# SPLIT CONVERSATIONS
# -------------------------
conversations = raw_text.split("---")

# remove empty conversations
conversations = [c.strip() for c in conversations if c.strip()]

# -------------------------
# PROCESS ALL CONVERSATIONS
# -------------------------
all_results = []

for i, convo in enumerate(conversations, start=1):

    print(f"\n========== Conversation {i} ==========\n")

    result = process_call(convo)

    all_results.append(result)

    print(json.dumps(result, indent=4, ensure_ascii=False))

# -------------------------
# SAVE OUTPUT TO FILE
# -------------------------
with open("output.json", "w", encoding="utf-8") as outfile:
    json.dump(all_results, outfile, indent=4, ensure_ascii=False)

print("\n✅ All conversations processed.")