import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home(client):
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data['message'] == 'User Management System'

def test_create_user_missing_fields(client):
    response = client.post('/users', json={})
    assert response.status_code == 400
    assert 'error' in response.get_json()

def test_login_failure(client):
    response = client.post('/login', json={"email": "wrong@example.com", "password": "badpass"})
    assert response.status_code == 401
    assert response.get_json()['status'] == 'failed'
