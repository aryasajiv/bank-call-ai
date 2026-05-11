import re

PCI_PATTERN = r"\b(?:\d[ -]*?){13,19}\b"

def detect_pci(text):
    return re.findall(PCI_PATTERN, text)

def mask_pci(text):
    return re.sub(PCI_PATTERN, "****PCI_MASKED****", text)