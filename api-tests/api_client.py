import requests
from config import BASE_URL


class APIClient:

    def __init__(self):
        self.session = requests.Session()
        self.base_url = BASE_URL

    def get(self, endpoint, params=None):
        return self.session.get(
            f"{self.base_url}{endpoint}",
            params=params
        )

    def post(self, endpoint, payload):
        return self.session.post(
            f"{self.base_url}{endpoint}",
            json=payload
        )