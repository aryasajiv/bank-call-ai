from utils import detect_pci, mask_pci
from llm import translate, analyze_call
import json


# -------------------------
# SAFE TRUNCATION
# -------------------------
def safe_truncate(text, max_chars=1200):
    return text[:max_chars]


# -------------------------
# SAFE JSON
# -------------------------
def safe_json_loads(data):

    try:
        return json.loads(data)

    except:
        return {}


# -------------------------
# MAIN PIPELINE
# -------------------------
def process_call(arabic_text):

    # PCI detection
    pci_found = detect_pci(arabic_text)

    # PCI masking
    masked_text = mask_pci(arabic_text)

    # truncate
    safe_text = safe_truncate(masked_text)

    # translate
    english_text = translate(safe_text)

    # ONE AI CALL ONLY
    analysis_raw = analyze_call(english_text)

    analysis = safe_json_loads(analysis_raw)

    # final output
    return {

        "pci_detected": len(pci_found) > 0,

        "translated_text": english_text,

        "call_type": analysis.get("call_type"),

        "summary": analysis.get("summary"),

        "score": analysis.get("score"),

        "customer_request": analysis.get("customer_request"),

        "agent_resolution": analysis.get("agent_resolution")
    }