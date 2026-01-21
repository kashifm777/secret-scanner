import os
import re

# Simple patterns for common secrets
SECRETS_PATTERNS = {
    "API_KEY": r"(api_key|apikey|secret|password|token)[\s]*[:=][\s]*['\"][a-zA-Z0-9_-]+['\"]",
    "IP_ADDR": r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"
}

def scan_for_secrets(directory):
    for root, _, files in os.walk(directory):
        if '.git' in root: continue # Skip git internal folder
        for file in files:
            path = os.path.join(root, file)
            try:
                with open(path, 'r', errors='ignore') as f:
                    content = f.read()
                    for key, pattern in SECRETS_PATTERNS.items():
                        if re.search(pattern, content, re.IGNORECASE):
                            print(f"⚠️ POTENTIAL {key} FOUND IN: {path}")
            except Exception as e:
                pass

scan_for_secrets('.')
