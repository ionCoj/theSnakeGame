from app import db, User

def test_validatescore_adds_one_point(client):
    client.post("/register", data = {"username":"bob", "password":"123"})
    response = client.post("/validatescore")
    assert response.json["tempScore"] == 1
    response = client.post("validatescore")
    assert response.json["tempScore"] == 2

def test_updatescore_keeps_best_score(client):
    client.post("/register", data = {"username":"bob", "password":"123"})
    for _ in range(3):
        client.post("/validatescore")
    client.post("/updatescore")
    response = client.get("/getusersscores")
    assert response.json[0]['score'] == 3
    client.post("/validatescore")
    client.post("/updatescore")
    response = client.get("/getusersscores")
    assert response.json[0]['score'] == 3

def test_points_too_fast_are_rejected(client, app):
    # Arrange: turn the rule on, then register "bob"
    app.config["MIN_SECONDS_BETWEEN_POINTS"] = 0.1
    client.post("/register", data = {"username":"bob", "password":"123"})


    # Act: two points, one right after the other
    first = client.post("/validatescore")
    second = client.post("/validatescore")

    # Assert: the first is accepted, the second is refused
    assert first.status_code == 200
    assert second.status_code == 429
