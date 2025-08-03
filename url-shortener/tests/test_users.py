def test_create_user_success(client):
    r = client.post('/users', json={"name":"Alice","email":"alice@example.com","password":"pass123"})
    assert r.status_code == 201
    assert "user_id" in r.get_json()

def test_get_user_notfound(client):
    r = client.get('/user/99999')
    assert r.status_code == 404
    assert r.get_json()['error'] == "User not found"

def test_login_success(client):
    client.post('/users', json={"name":"Tom","email":"tom@example.com","password":"secret"})
    r = client.post('/login', json={"email":"tom@example.com","password":"secret"})
    assert r.status_code == 200
    assert r.get_json()['status'] == "success"
