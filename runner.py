import sys
import json
import time

from agents.translate_agent import translate
from agents.pci_agent import check_pci
from agents.summary_agent import summarize_call
from agents.interaction_agent import score_interaction
from agents.request_response_agent import extract_request_response


def load_data():
    with open("input_arabic.txt", "r", encoding="utf-8") as f:
        data = f.read()

    return [c.strip() for c in data.split("---") if c.strip()]


conversations = load_data()


def run_translate():
    output = []

    for i, convo in enumerate(conversations):
        print(f"Translating {i + 1}")

        try:
            result = translate(convo, i + 1)
            output.append(result)

            time.sleep(1.5)

        except Exception as e:
            print("Translate error:", e)
            time.sleep(2)

    with open("translate_output.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4, ensure_ascii=False)

    print("Translation complete")


def run_pci():
    with open("translate_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    output = []

    for item in data:
        print(f"PCI check {item['conversation_id']}")

        try:
            result = check_pci(item)

            output.append({
                "conversation_id": item["conversation_id"],
                "pci": result
            })

        except Exception as e:
            print("PCI error:", e)

    with open("pci_output.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4, ensure_ascii=False)

    print("PCI complete")


def run_summary():
    with open("translate_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    results = []

    for convo in data:
        print(f"Summary {convo['conversation_id']}")

        try:
            results.append(summarize_call(convo))

        except Exception as e:
            print("Summary error:", e)

    with open("summary_output.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("Summary complete")


def run_interaction():
    with open("translate_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    results = []

    for convo in data:
        print(f"Interaction {convo['conversation_id']}")

        try:
            pci_result = check_pci(convo)
            results.append(score_interaction(convo, pci_result))

        except Exception as e:
            print("Interaction error:", e)

    with open("interaction_output.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("Interaction complete")


def run_request_response():
    with open("translate_output.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    results = []

    for convo in data:
        print(f"RR {convo['conversation_id']}")

        try:
            results.append(extract_request_response(convo))

        except Exception as e:
            print("RR error:", e)

    with open("request_response_output.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("Request-response complete")


def run_all():
    run_translate()
    run_pci()
    run_summary()
    run_interaction()
    run_request_response()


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