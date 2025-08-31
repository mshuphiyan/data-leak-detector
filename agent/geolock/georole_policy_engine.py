# agent/geolock/georole_policy_engine.py

from typing import List, Dict

class GeoRolePolicyEngine:
    """
    Evaluates per-user country/role policies.
    In DEV mode, returns demo actions; in PROD, evaluates real Teams participant attributes.
    """

    def __init__(self, dev_mode: bool = True):
        self.dev_mode = dev_mode
        # Example country-based rules
        self.country_rules = {
            "US": ["ALLOW"],
            "IN": ["BLUR"],
            "PL": ["BLUR"]
        }
        # Demo participants if dev_mode
        self.demo_users = [
            {"id": "u1", "country": "US"},
            {"id": "u2", "country": "IN"},
            {"id": "u3", "country": "PL"},
            {"id": "u4", "country": "US"},
        ]

    def evaluate(self, user: Dict, findings: List[str]) -> List[str]:
        """
        Determine actions for a given user based on country and sensitive content.
        """
        if self.dev_mode:
            # Use demo users mapping
            country = user.get("country", "US")
        else:
            country = user.get("country", "US")  # Replace with real Teams user attributes

        # If sensitive content detected, return action based on country
        if findings:
            return self.country_rules.get(country, ["ALLOW"])
        return ["ALLOW"]
