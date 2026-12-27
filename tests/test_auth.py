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