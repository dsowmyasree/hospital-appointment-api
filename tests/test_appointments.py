def create_patient(client):
    return client.post(
        "/patients",
        json={"name": "Alice", "email": "alice@example.com", "phone": "9876543210"},
    ).json()["id"]


def create_doctor(client):
    return client.post(
        "/doctors",
        json={"name": "Dr. Smith", "specialization": "Cardiology"},
    ).json()["id"]


def appointment_payload(patient_id, doctor_id, start, end):
    return {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "appointment_start": start,
        "appointment_end": end,
    }


def test_create_and_get_appointment(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    response = client.post(
        "/appointments",
        json=appointment_payload(
            patient_id, doctor_id, "2026-08-20T10:00:00", "2026-08-20T11:00:00"
        ),
    )
    assert response.status_code == 201
    assert client.get("/appointments").status_code == 200
    assert client.get("/appointments/1").status_code == 200


def test_overlapping_appointment_rejected(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    first = appointment_payload(
        patient_id, doctor_id, "2026-08-20T10:00:00", "2026-08-20T11:00:00"
    )
    assert client.post("/appointments", json=first).status_code == 201

    overlapping = appointment_payload(
        patient_id, doctor_id, "2026-08-20T10:30:00", "2026-08-20T11:30:00"
    )
    response = client.post("/appointments", json=overlapping)
    assert response.status_code == 409


def test_back_to_back_appointment_allowed(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    first = appointment_payload(
        patient_id, doctor_id, "2026-08-20T10:00:00", "2026-08-20T11:00:00"
    )
    second = appointment_payload(
        patient_id, doctor_id, "2026-08-20T11:00:00", "2026-08-20T12:00:00"
    )
    assert client.post("/appointments", json=first).status_code == 201
    assert client.post("/appointments", json=second).status_code == 201


def test_missing_patient_or_doctor(client):
    response = client.post(
        "/appointments",
        json=appointment_payload(999, 999, "2026-08-20T10:00:00", "2026-08-20T11:00:00"),
    )
    assert response.status_code == 404


def test_missing_appointment(client):
    response = client.get("/appointments/999")
    assert response.status_code == 404


def test_invalid_time_range(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)
    response = client.post(
        "/appointments",
        json=appointment_payload(
            patient_id, doctor_id, "2026-08-20T11:00:00", "2026-08-20T10:00:00"
        ),
    )
    assert response.status_code == 422
