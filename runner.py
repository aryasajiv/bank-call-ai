import sys
import json

from agents.translate_agent import translate
from agents.pci_agent import check_pci
from agents.summary_agent import summarize_call
from agents.interaction_agent import score_interaction
from agents.request_response_agent import extract_request_response


# -----------------------------
# LOAD DATA
# -----------------------------
def load_data():
    with open("input_arabic.txt", "r", encoding="utf-8") as f:
        data = f.read()

    return [c.strip() for c in data.split("---") if c.strip()]


conversations = load_data()


# -----------------------------
# TRANSLATE
# -----------------------------
def run_translate():
    output = []

    for i, convo in enumerate(conversations):
        print(f"Translating {i+1}")
        result = translate(convo, i+1)
        output.append(result)

    with open("translate_output.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4, ensure_ascii=False)

    print("Translation complete")


# -----------------------------
# PCI
# -----------------------------
def run_pci():
    with open("translate_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    output = []

    for item in data:
        print(f"PCI check {item['conversation_id']}")
        result = check_pci(item)

        output.append({
            "conversation_id": item["conversation_id"],
            "pci": result
        })

    with open("pci_output.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4, ensure_ascii=False)

    print("PCI complete")


# -----------------------------
# SUMMARY
# -----------------------------
def run_summary():
    with open("translate_output.json", "r", encoding="utf-8") as f:
        translated_data = json.load(f)

    results = []

    for convo in translated_data:
        print("Processing:", convo["conversation_id"])
        summary = summarize_call(convo)
        results.append(summary)

    with open("summary_output.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("Summary complete")


# -----------------------------
# INTERACTION
# -----------------------------
def run_interaction():
    with open("translate_output.json", "r", encoding="utf-8") as f:
        translated_data = json.load(f)

    interaction_results = []

    for convo in translated_data:
        print(f"Processing conversation {convo.get('conversation_id')}")

        pci_result = check_pci(convo)
        interaction_result = score_interaction(convo, pci_result)

        interaction_results.append(interaction_result)

    with open("interaction_output.json", "w", encoding="utf-8") as f:
        json.dump(interaction_results, f, indent=2, ensure_ascii=False)

    print("Interaction scoring completed")


# -----------------------------
# REQUEST RESPONSE
# -----------------------------
def run_request_response():
    with open("translate_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    results = []

    for convo in data:
        print(f"Processing RR {convo['conversation_id']}")
        rr = extract_request_response(convo)
        results.append(rr)

    with open("request_response_output.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("Request-response extraction complete")


# -----------------------------
# RUN ALL
# -----------------------------
def run_all():
    run_translate()
    run_pci()
    run_summary()
    run_interaction()
    run_request_response()


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: py runner.py [translate|pci|summary|interaction|request_response|all]")
        sys.exit()

    command = sys.argv[1]

    if command == "translate":
        run_translate()

    elif command == "pci":
        run_pci()

    elif command == "summary":
        run_summary()

    elif command == "interaction":
        run_interaction()

    elif command == "request_response":
        run_request_response()

    elif command == "all":
        run_all()

    else:
        print("Invalid command")