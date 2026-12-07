
import pytest
from unittest.mock import MagicMock, patch

import app as medtrack


@pytest.fixture
def client():
    medtrack.app.config["TESTING"] = True
    medtrack.app.config["SECRET_KEY"] = "test-secret-key"

    with medtrack.app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {
        "status": "Application Running"
    }


def test_login_page(client):
    response = client.get("/login")
    assert response.status_code == 200


def test_register_page(client):
    response = client.get("/register")
    assert response.status_code == 200


def test_logout_redirect(client):
    response = client.get("/logout")

    assert response.status_code == 302
    assert response.location.endswith("/login")


def test_doctor_dashboard_requires_login(client):
    response = client.get("/doctor_dashboard")

    assert response.status_code == 302
    assert response.location.endswith("/login")


def test_patient_dashboard_requires_login(client):
    response = client.get("/patient_dashboard")

    assert response.status_code == 302
    assert response.location.endswith("/login")


def test_book_appointment_requires_login(client):
    response = client.get("/book_appointment")

    assert response.status_code == 302
    assert response.location.endswith("/login")


def test_view_patient_appointments_requires_login(client):
    response = client.get("/view_appointment_patient")

    assert response.status_code == 302
    assert response.location.endswith("/login")


def test_view_doctor_appointments_requires_login(client):
    response = client.get("/view_appointment_doctor")

    assert response.status_code == 302
    assert response.location.endswith("/login")


def test_submit_diagnosis_requires_login(client):
    response = client.get("/submit_diagnosis")

    assert response.status_code == 302
    assert response.location.endswith("/login")
