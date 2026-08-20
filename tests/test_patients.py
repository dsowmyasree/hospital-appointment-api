def test_create_patient(client):
    response = client.post(
        "/patients",
        json={"name": "Alice Johnson", "email": "alice@example.com", "phone": "9876543210"},
    )
    assert response.status_code == 201
    assert response.json()["name"] == "Alice Johnson"


def test_get_patients_and_patient(client):
    client.post(
        "/patients",
        json={"name": "Alice Johnson", "email": "alice@example.com", "phone": "9876543210"},
    )
    assert client.get("/patients").status_code == 200
    assert client.get("/patients/1").status_code == 200


def test_missing_patient(client):
    response = client.get("/patients/999")
    assert response.status_code == 404


def test_duplicate_patient_email(client):
    data = {"name": "Alice", "email": "alice@example.com", "phone": "9876543210"}
    assert client.post("/patients", json=data).status_code == 201
    response = client.post("/patients", json=data)
    assert response.status_code == 409
