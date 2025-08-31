# agent/main.py

import os
import time
from datetime import datetime

# --- Existing OCR / Text policy imports ---
from agent.capture.screen_capture import capture_screen
from agent.ocr.extractor import extract_text_from_image
from agent.classifiers.text_classifier import classify_text
from agent.policy_engine.evaluator import evaluate_policies
from agent.enforcer.action_handler import take_action

# --- GeoLock / Location-based enforcement imports ---
from agent.geolock.geolocator import GeoLocator
from agent.geolock.policy_engine import GeoPolicyEngine
from agent.geolock.agents.screen_agent import ScreenAgent
from agent.meeting_api.teams_api import TeamsAPI

# --- Config ---
SCAN_INTERVAL = 5  # seconds
SYSTEM_MODE = os.getenv("SYSTEM_MODE", "demo").lower()
DEV_MODE = SYSTEM_MODE != "prod"

def main():
    print(f"[Agent] Starting Teams monitor in {'PROD' if not DEV_MODE else 'DEMO'} mode...")

    # Initialize components
    geo_locator = GeoLocator()
    geo_policy_engine = GeoPolicyEngine(zones_file="agent/config/zones.json")
    screen_agent = ScreenAgent(system_mode=SYSTEM_MODE)
    teams_api = TeamsAPI(jwt_token=os.getenv("TEAMS_JWT"), dev_mode=DEV_MODE)

    while True:
        try:
            # --- GeoLock Enforcement ---
            location = geo_locator.get_location()
            geo_actions = geo_policy_engine.evaluate(location)
            if geo_actions:
                print(f"[GeoLock] Outside allowed zone. Applying actions: {geo_actions}")
                screen_agent.apply(geo_actions, screen_image=None)  # in PROD real image can be passed

            # --- Fetch participants safely ---
            participants = teams_api.get_participants_safe()

            # --- Screen Monitoring / OCR / Policy ---
            image = capture_screen()
            text_blocks = extract_text_from_image(image)
            findings = classify_text(text_blocks)
            policy_result = evaluate_policies(findings)
            take_action(policy_result, image)

            # --- Per-participant screen enforcement ---
            for p in participants:
                if p["country"].lower() != "us":
                    screen_agent.blur_for_user(p["user_id"], image)
                else:
                    screen_agent.allow_for_user(p["user_id"], image)

        except Exception as e:
            print(f"[Agent] Error during cycle: {e}")

        time.sleep(SCAN_INTERVAL)


if __name__ == "__main__":
    main()
