# agent/geolock/teams_api.py

import requests

class TeamsAPI:
    def __init__(self, jwt_token=None, dev_mode=True):
        self.jwt_token = jwt_token
        self.dev_mode = dev_mode

    def get_participants(self):
        if self.dev_mode:
            return self._demo_participants()
        else:
            return self._fetch_live_participants()

    def get_participants_safe(self):
        try:
            participants = self.get_participants()
            safe_list = []
            for p in participants:
                if isinstance(p, dict) and "user_id" in p and "country" in p:
                    safe_list.append(p)
                else:
                    print(f"[TeamsAPI] Skipping invalid participant entry: {p}")
            return safe_list
        except Exception as e:
            print(f"[TeamsAPI] Exception fetching participants: {e}")
            return []

    def _demo_participants(self):
        return [
            {"user_id": "u1", "country": "us"},
            {"user_id": "u2", "country": "india"},
            {"user_id": "u3", "country": "poland"},
            {"user_id": "u4", "country": "us"},
        ]

    def _fetch_live_participants(self):
        if not self.jwt_token:
            raise ValueError("JWT token required for production Teams API")
        try:
            url = "https://graph.microsoft.com/v1.0/me/onlineMeetings"
            headers = {"Authorization": f"Bearer {self.jwt_token}"}
            resp = requests.get(url, headers=headers, timeout=5)

            if resp.status_code != 200:
                print(f"[TeamsAPI] Failed to fetch participants: {resp.json()}")
                return []

            data = resp.json()
            participants = []
            for user in data.get("participants", []):
                participants.append({
                    "user_id": user.get("id"),
                    "country": user.get("country", "us").lower()
                })
            return participants

        except Exception as e:
            print(f"[TeamsAPI] Error fetching participants: {e}")
            return []
