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
    
