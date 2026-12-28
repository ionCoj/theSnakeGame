from app import db, User

def test_duplicate_username_is_rejected(client, app):
    # Arrange: register "bob"
    client.post("/register", data={"username": "bob", "password": "123"})
    # Act: register "bob" again
    response = client.post("/register", data={"username": "bob", "password": "123"})


    # Assert 1: the message is on the page
    assert "Username already exists. Please choose a different one." in response.text

    # Assert 2: only one user was saved
    with app.app_context():
        assert db.session.query(User).count() == 1

def test_right_password_logs_in(client):
    # Arrange: register "bob", then log out
    client.post("/register", data = {"username" : "bob", "password": "123"})
    client.post("/logout")

    # Act: log in with the right password
    client.post("/login", data = {"username" : "bob", "password": "123"})


    # Assert: the game page opens
    response = client.get("/playgame")
    assert response.status_code == 200

def test_wrong_password_is_rejected(client):
    client.post("/register", data = {"username" : "bob", "password": "123"})
    client.post("/logout")
    response = client.post("/login", data = {"username" : "bob", "password": "wrong"})
    assert 'Invalid username or password.' in response.text
    game_response = client.get("/playgame")
    assert game_response.status_code == 302

def test_playgame_requires_login(client):
    response = client.get("/playgame")
    assert response.status_code == 302
    assert 'login' in response.location

def test_logout_logs_out(client):
    client.post("/register", data = {"username" : "bob", "password": "123"})
    legal_response = client.get("/playgame")
    assert legal_response.status_code == 200
    client.post("/logout")
    illegal_response = client.get("/playgame")
    assert illegal_response.status_code == 302 and 'login' in illegal_response.location

def test_username_with_html_is_rejected(client, app):
    response = client.post("/register", data = {"username" : "<img src=x>", "password": "123"})
    assert "Usernames can only contain letters and numbers." in response.text
    with app.app_context():
            assert db.session.query(User).count() == 0

    
