# agent/geolock/policy_engine.py

import os
import json
import base64
from agent.utils.security import load_encrypted_config  # optional if encrypted zones

class GeoPolicyEngine:
    """
    Enforces GeoLock based on allowed zones from zones.json
    """

    def __init__(self, zones_file="agent/config/zones.json"):
        self.allowed_zones = self._load_zones(zones_file)

    def _load_zones(self, zones_file):
        """
        Load zones.json (base64 encoded)
        """
        if not os.path.exists(zones_file):
            print(f"[GeoPolicyEngine] Config file not found: {zones_file}")
            return []

        try:
            with open(zones_file, "r") as f:
                data = f.read().strip()
                try:
                    # Try Base64 decode
                    decoded = base64.b64decode(data).decode("utf-8")
                    zones = json.loads(decoded)
                except Exception:
                    # fallback plain JSON
                    zones = json.loads(data)
                print(f"[GeoPolicyEngine] Loaded {len(zones)} allowed zones")
                return zones
        except Exception as e:
            print(f"[GeoPolicyEngine] Failed to load config: {e}")
            return []

    def evaluate(self, current_location):
        """
        Returns actions if outside allowed zones
        current_location: dict {"lat": float, "lng": float}
        """
        if not self.allowed_zones:
            return ["LOCKDOWN"]

        for zone in self.allowed_zones:
            if self._inside_zone(current_location, zone):
                return []
        return ["LOCKDOWN"]

    def _inside_zone(self, loc, zone):
        """
        Check if loc is inside the zone radius (meters)
        """
        import math

        def haversine(lat1, lon1, lat2, lon2):
            R = 6371000  # radius in meters
            phi1, phi2 = math.radians(lat1), math.radians(lat2)
            d_phi = math.radians(lat2 - lat1)
            d_lambda = math.radians(lon2 - lon1)
            a = (math.sin(d_phi / 2) ** 2 +
                 math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2)
            return 2 * R * math.asin(math.sqrt(a))

        distance = haversine(loc["lat"], loc["lng"], zone["lat"], zone["lng"])
        return distance <= zone.get("radius", 0)
