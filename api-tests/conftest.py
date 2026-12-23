import json
import pytest
from api_client import APIClient


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user_payload():
    with open("api-tests/test_data/user_data.json") as file:
        return json.load(file)["create_user"]