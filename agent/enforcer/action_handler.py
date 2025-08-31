# agent/enforcer/action_handler.py

import cv2
from datetime import datetime
import os

SAVE_LOG_DIR = "logs"
os.makedirs(SAVE_LOG_DIR, exist_ok=True)

def blur_image(image, strength=25):
    return cv2.GaussianBlur(image, (strength, strength), 0)

def take_action(policy_result, image):
    if not policy_result["violation"]:
        print("[Agent] ✅ No violation.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    if "log" in policy_result["actions"]:
        log_path = os.path.join(SAVE_LOG_DIR, f"violation_{timestamp}.jpg")
        cv2.imwrite(log_path, image)
        print(f"[Agent] 📝 Logged violation to {log_path}")

    if "warn" in policy_result["actions"]:
        print(f"[Agent] ⚠️ Warning: {policy_result['reason']}")

    if "blur" in policy_result["actions"]:
        blurred = blur_image(image)
        cv2.imshow("Blurred Screen - Violation Detected", blurred)
        cv2.waitKey(1000)  # Show briefly
        cv2.destroyAllWindows()
