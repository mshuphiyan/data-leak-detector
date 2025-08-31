import json, base64
from pathlib import Path

# Define allowed zones
zones = [
    {"name": "US HQ", "lat": 37.7749, "lng": -122.4194, "radius": 5000}
]

# Convert JSON to string and encode as Base64
encoded = base64.b64encode(json.dumps(zones).encode("utf-8")).decode("utf-8")

# Save to agent/config/zones.json
zones_file = Path("agent/config/zones.json")
zones_file.parent.mkdir(parents=True, exist_ok=True)
zones_file.write_text(encoded)

print(f"✅ zones.json created at {zones_file.resolve()}")
