def test_create_doctor(client):
    response = client.post(
        "/doctors",
        json={"name": "Dr. Smith", "specialization": "Cardiology"},
    )
    assert response.status_code == 201
    assert response.json()["specialization"] == "Cardiology"


def test_get_doctors_and_doctor(client):
    client.post(
        "/doctors",
        json={"name": "Dr. Smith", "specialization": "Cardiology"},
    )
    assert client.get("/doctors").status_code == 200
    assert client.get("/doctors/1").status_code == 200


def test_missing_doctor(client):
    response = client.get("/doctors/999")
    assert response.status_code == 404
