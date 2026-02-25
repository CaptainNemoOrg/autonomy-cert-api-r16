"""Tests for Autonomous Certification API."""
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_check():
    """Test health endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data


def test_create_certification():
    """Test creating a certification."""
    payload = {
        "name": "Test Cert",
        "description": "A test certification",
        "status": "active"
    }
    response = client.post("/certifications", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == payload["name"]
    assert data["description"] == payload["description"]
    assert data["status"] == payload["status"]
    assert "id" in data
    assert "created_at" in data


def test_list_certifications():
    """Test listing certifications."""
    response = client.get("/certifications")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_certification():
    """Test getting a certification by ID."""
    # First create one
    payload = {"name": "Get Test", "description": "Test get", "status": "pending"}
    create_resp = client.post("/certifications", json=payload)
    cert_id = create_resp.json()["id"]
    
    # Then get it
    response = client.get(f"/certifications/{cert_id}")
    assert response.status_code == 200
    assert response.json()["id"] == cert_id


def test_get_nonexistent_certification():
    """Test getting a non-existent certification."""
    response = client.get("/certifications/nonexistent")
    assert response.status_code == 404