# agent/meeting_api/meeting_api.py

from abc import ABC, abstractmethod

class MeetingAPI(ABC):
    """
    Abstract interface for all meeting platform integrations.
    """

    @abstractmethod
    def get_live_participants(self, meeting_id):
        """
        Returns a list of dicts:
        [{ "user_id": str, "country": str, "role": str }]
        """
        pass
