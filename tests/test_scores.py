def test_validatescore_adds_one_point(client):
    client.post("/register", data = {"username":"bob", "password":"123"})
    response = client.post("/validatescore")
    assert response.json["tempScore"] == 1
    response = client.post("validatescore")
    assert response.json["tempScore"] == 2
