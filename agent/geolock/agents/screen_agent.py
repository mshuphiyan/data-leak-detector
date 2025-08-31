# agent/geolock/agents/screen_agent.py

import os
from datetime import datetime
import cv2
import numpy as np

class ScreenAgent:
    """
    Handles screen enforcement per participant or globally.
    Supports DEMO (logs & blur images) and PROD (actual screen lock/blur).
    """

    def __init__(self, system_mode="demo"):
        self.system_mode = system_mode.lower()
        self.agent_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.logs_dir = os.path.join(self.agent_root, "logs")
        os.makedirs(self.logs_dir, exist_ok=True)
        
    def apply(self, actions, screen_image=None):
        """
        Apply actions like LOCKDOWN or BLUR on entire screen
        """
        if screen_image is None:
            print("[ScreenAgent] Warning: screen_image is None, skipping action.")
            return

        for action in actions:
            if action.upper() == "LOCKDOWN":
                if self.system_mode == "prod":
                    # TODO: implement real OS lock
                    print("[ScreenAgent] 🔒 Locking screen (PROD placeholder)")
                else:
                    print("[ScreenAgent] (DEV) Lock screen skipped (demo mode)")

            elif action.upper() == "BLUR":
                blurred = cv2.GaussianBlur(screen_image, (51, 51), 0)
                self._save_blurred_image("all", blurred)

    def _lock_screen(self, screen_image):
        """
        Actual screen lock implementation for PROD.
        """
        try:
            # For cross-platform, implement OS-specific commands here.
            # Placeholder: save screenshot before lock
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_path = os.path.join(self.logs_dir, f"lock_screen_{ts}.jpg")
            cv2.imwrite(file_path, screen_image)
            print(f"[ScreenAgent] Screen locked, screenshot saved to {file_path}")
        except Exception as e:
            print(f"[ScreenAgent] Failed to lock screen: {e}")

    def blur_for_user(self, user_id, screen_image):
        """
        Blur screen for a specific user.
        In PROD, implement selective overlay / real-time blur.
        In DEMO, just save blurred image to logs.
        """
        try:
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            if screen_image is not None:
                blurred = cv2.GaussianBlur(screen_image, (51, 51), 30)
                if self.system_mode == "prod":
                    # TODO: integrate with real user session for selective blur
                    pass  # Placeholder for PROD overlay
                file_path = os.path.join(self.logs_dir, f"blur_{user_id}_{ts}.jpg")
                cv2.imwrite(file_path, blurred)
                print(f"[ScreenAgent] {'Blurring' if self.system_mode=='demo' else 'Blurred'} screen for {user_id}")
                print(f"[ScreenAgent] 📝 Logged blurred screen for {user_id} to {file_path}")
            else:
                print(f"[ScreenAgent] (DEV) Would blur screen for {user_id} (no image provided)")
        except Exception as e:
            print(f"[ScreenAgent] Error blurring screen for {user_id}: {e}")

    def allow_for_user(self, user_id, screen_image):
        """
        Allow user to see screen.
        In DEMO, just logs. In PROD, ensures overlay removed / full screen visible.
        """
        if self.system_mode == "demo":
            print(f"[ScreenAgent] (DEV) Allowing screen for {user_id}")
        else:
            # Implement PROD logic to remove blur overlay
            print(f"[ScreenAgent] Allowing screen for {user_id} (PROD)")

    def save_violation(self, screen_image):
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(self.logs_dir, f"violation_{ts}.jpg")
        cv2.imwrite(file_path, screen_image)
        print(f"[Agent] 📝 Logged violation to {file_path}")

    