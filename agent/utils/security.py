# agent/utils/security.py

import json
import base64
from pathlib import Path

def load_encrypted_config(file_path: str):
    """
    Load encrypted JSON config (for allowed zones)
    and return as Python dict.
    Currently uses simple Base64 encoding for demo.
    TODO: Replace with real encryption for production.
    """
    path = Path(file_path)
    if not path.exists():
        print(f"[Security] Config file not found: {file_path}")
        return []

    try:
        # Read Base64-encoded content
        with open(path, "r") as f:
            encoded = f.read()

        # Decode Base64
        decoded = base64.b64decode(encoded).decode("utf-8")
    
        # Parse JSON
        config = json.loads(decoded)
        return config

    except Exception as e:
        print(f"[Security] Failed to load config: {e}")
        return []
