# agent/classifiers/text_classifier.py

import re

SENSITIVE_KEYWORDS = [
    "US PERSON ONLY", "EXPORT CONTROLLED", "CONFIDENTIAL", "SECRET",
    "PII", "SSN", "PASSPORT", "RESTRICTED", "TOP SECRET"
]

PROD_URL_PATTERNS = [
    r"\bprod(\.|-)", r"internal\.", r"\.gov", r"env=prod", r"https:\/\/.*\.nasa\.gov"
]

PII_PATTERNS = [
    r"\b\d{3}-\d{2}-\d{4}\b",  # SSN format
    r"\b[A-Z]{2}\d{7}\b",      # US Passport format
    r"\b[A-Z][a-z]+ [A-Z][a-z]+\b"  # Full name pattern
]

def classify_text(text_blocks):
    findings = {
        "keywords": [],
        "urls": [],
        "pii": []
    }
    for text in text_blocks:
        lower = text.lower()

        for keyword in SENSITIVE_KEYWORDS:
            if keyword.lower() in lower:
                findings["keywords"].append(keyword)

        for pattern in PROD_URL_PATTERNS:
            if re.search(pattern, text):
                findings["urls"].append(text)

        for pii_regex in PII_PATTERNS:
            if re.search(pii_regex, text):
                findings["pii"].append(text)

    return findings
