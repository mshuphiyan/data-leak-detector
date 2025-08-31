import json, base64
from pathlib import Path

# Path to your current plain JSON
input_file = Path("agent/config/zones.json")
output_file = input_file  # overwrite same file

# Read the plain JSON
with open(input_file, "r") as f:
    data = f.read()

# Encode as Base64
encoded = base64.b64encode(data.encode("utf-8")).decode("utf-8")

# Write back to the same file
with open(output_file, "w") as f:
    f.write(encoded)

print(f"✅ zones.json encoded to Base64 at {output_file.resolve()}")
