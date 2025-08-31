# agent/utils/secure_logger.py

import os
from datetime import datetime
from cryptography.fernet import Fernet
from PIL import Image
import io

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)
# Generate your key once and store securely
FERNET_KEY = Fernet.generate_key()
fernet = Fernet(FERNET_KEY)

def save_violation(screen_np, user_id, logs_dir="logs"):
    os.makedirs(logs_dir, exist_ok=True)
    filename = os.path.join(
        logs_dir,
        f"violation_{user_id}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    )
    from PIL import Image
    if not isinstance(screen_np, Image.Image):
        screen_image = Image.fromarray(screen_np)
    else:
        screen_image = screen_np
    screen_image.save(filename)
    print(f"[Agent] 📝 Logged violation to {filename}")
