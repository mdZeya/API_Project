import uuid

import pytest
import json
from utils.api_client import APIClient

@pytest.fixture(scope="module")
def api_client():
    return APIClient()

def test_get_users(api_client):
    response = api_client.get("users")
    print(json.dumps(response.json(),indent=4))
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_create_users(api_client):
    user_data = {
        'name' : 'Zeya123',
        'username' : 'Qa Zeya',
        'email' : 'zeya123@gmail.com'
    }
    response = api_client.post("users", user_data)
    print(json.dumps(response.json(),indent=4))
    assert response.status_code == 201
    assert response.json()['name'] == 'Zeya123'

def test_update_users(api_client):
    user_data = {
        'name' : 'Zeya12356',
        'username' : 'Qa Zeya',
        'email' : 'zeya12356@gmail.com'
    }
    response = api_client.put("users/1", user_data)
    print(json.dumps(response.json(),indent=4))
    assert response.status_code in [200,201]
    assert response.json()['name'] == 'Zeya12356'

def test_delete_users(api_client):
    response = api_client.delete("users/1")
    print(json.dumps(response.json(),indent=4))
    assert response.status_code in [200,201]

def test_create_new_users(api_client,load_user_data):


    user_data = load_user_data["new_user"]
    unique_email = f"{uuid.uuid4().hex[:8]}@gmail.com"
    print(unique_email)
    user_data["email"] = unique_email
    response = api_client.post("users", user_data)
    print(json.dumps(response.json(),indent=4))
    assert response.status_code == 201
    assert response.json()['name'] == 'Zeya123567'
