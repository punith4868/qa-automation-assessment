from endpoints import USERS


def test_get_users(api_client):

    response = api_client.get(
        USERS,
        params={"page": 2}
    )

    assert response.status_code == 200
    response_data = response.json()
    assert "data" in response_data
    assert len(response_data["data"]) > 0


def test_create_user(api_client, user_payload):

    response = api_client.post(
        USERS,
        user_payload
    )

    assert response.status_code == 201
    response_data = response.json()
    assert response_data["name"] == user_payload["name"]
    assert response_data["job"] == user_payload["job"]
    assert "id" in response_data


def test_get_non_existing_user(api_client):
    response = api_client.get(f"{USERS}/999")
    assert response.status_code == 404