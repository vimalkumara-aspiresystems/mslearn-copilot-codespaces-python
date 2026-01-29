import pytest
from fastapi.testclient import TestClient
from main import app


client = TestClient(app)


def test_get_cities_spain():
    """Test the /cities/{country} route with Spain."""
    response = client.get("/cities/spain")
    
    assert response.status_code == 200
    
    data = response.json()
    assert data["country"] == "spain"
    assert len(data["cities"]) == 5
    assert "Madrid" in data["cities"]
    assert "Barcelona" in data["cities"]
    assert "Valencia" in data["cities"]
    assert "Seville" in data["cities"]
    assert "Bilbao" in data["cities"]


def test_get_cities_spain_case_insensitive():
    """Test that the route is case-insensitive for Spain."""
    response = client.get("/cities/Spain")
    
    assert response.status_code == 200
    data = response.json()
    assert data["country"] == "Spain"
    assert len(data["cities"]) == 5

    assert data["country"] == "Spain"
    assert len(data["cities"]) == 5
