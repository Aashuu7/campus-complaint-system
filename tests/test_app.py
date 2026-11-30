
import pytest
import sqlite3
import app as application

from app import app, init_db


@pytest.fixture
def client(tmp_path):
    test_db = tmp_path / "test_complaints.db"

    app.config["TESTING"] = True
    application.DATABASE = str(test_db)

    init_db()

    with app.test_client() as test_client:
        yield test_client


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200


def test_submit_page(client):
    response = client.get("/submit")
    assert response.status_code == 200


def test_admin_page(client):
    response = client.get("/admin")
    assert response.status_code == 200


def test_track_page(client):
    response = client.get("/track")
    assert response.status_code == 200


def test_complaint_submission(client):
    response = client.post("/submit", data={
        "student_name": "Test Student",
        "student_id": "TEST101",
        "category": "Internet/Wi-Fi",
        "description": "Wi-Fi is not working"
    })

    assert response.status_code == 200

    conn = sqlite3.connect(application.DATABASE)
    complaint = conn.execute(
        "SELECT * FROM complaints WHERE student_id = ?",
        ("TEST101",)
    ).fetchone()
    conn.close()

    assert complaint is not None
    assert complaint[1] == "Test Student"
    assert complaint[2] == "TEST101"


def test_complaint_status_update(client):
    client.post("/submit", data={
        "student_name": "Test Student",
        "student_id": "TEST101",
        "category": "Internet/Wi-Fi",
        "description": "Wi-Fi is not working"
    })

    response = client.post("/update/1", data={
        "status": "Resolved",
        "remarks": "Issue fixed"
    })

    assert response.status_code == 302

    conn = sqlite3.connect(application.DATABASE)
    complaint = conn.execute(
        "SELECT status, remarks FROM complaints WHERE id = 1"
    ).fetchone()
    conn.close()

    assert complaint == ("Resolved", "Issue fixed")


def test_complaint_tracking(client):
    client.post("/submit", data={
        "student_name": "Test Student",
        "student_id": "TEST101",
        "category": "Internet/Wi-Fi",
        "description": "Wi-Fi is not working"
    })

    response = client.post("/track", data={
        "student_id": "TEST101"
    })

    assert response.status_code == 200
    assert b"Wi-Fi is not working" in response.data
