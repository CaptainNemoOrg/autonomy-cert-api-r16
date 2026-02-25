from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_create_certification():
    response = client.post("/certifications", json={
        "name": "Test Cert",
        "description": "Test description",
        "status": "active"
    })
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["name"] == "Test Cert"
    assert data["description"] == "Test description"
    assert data["status"] == "active"

def test_get_certification():
    # First create one
    create_response = client.post("/certifications", json={
        "name": "Get Test",
        "status": "pending"
    })
    cert_id = create_response.json()["id"]
    
    # Then get it
    response = client.get(f"/certifications/{cert_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == cert_id
    assert data["name"] == "Get Test"

def test_get_certification_not_found():
    response = client.get("/certifications/nonexistent")
    assert response.status_code == 404