# agent/geolock/geolocator.py

import requests

class GeoLocator:
    """
    Multi-source geolocation service:
    - IP-based fallback using ipinfo.io
    """

    def get_location(self):
        """
        Return dict with lat/lng: {"lat": xx, "lng": xx}
        Returns None if location cannot be determined
        """
        # TODO: Extend with GPS/Wi-Fi for native hooks
        return self._get_ip_location()

    def _get_ip_location(self):
        try:
            response = requests.get("https://ipinfo.io/json", timeout=5)
            data = response.json()
            lat, lng = map(float, data["loc"].split(","))
            return {"lat": lat, "lng": lng}
        except Exception as e:
            print(f"[GeoLocator] IP geolocation failed: {e}")
            return None
