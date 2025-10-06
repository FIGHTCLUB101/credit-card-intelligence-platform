"""
API Tests
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "version" in data

def test_health_endpoint():
    """Test health check endpoint"""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"

def test_recommendation_endpoint():
    """Test recommendation endpoint"""
    request_data = {
        "user_profile": {
            "age": 30,
            "income_lakhs": 15,
            "monthly_spend": 35000,
            "credit_score": 750,
            "existing_cards": 2,
            "employment_type": "salaried",
            "preferred_category": "travel"
        },
        "num_recommendations": 3
    }
    
    response = client.post("/api/v1/recommend", json=request_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "recommendations" in data
    assert len(data["recommendations"]) <= 3
    assert "user_segment" in data

def test_segments_endpoint():
    """Test segments endpoint"""
    response = client.get("/api/v1/segments")
    assert response.status_code == 200
    
    data = response.json()
    assert "segments" in data
    assert "total_customers" in data
    assert len(data["segments"]) > 0

def test_invalid_user_profile():
    """Test with invalid user profile"""
    request_data = {
        "user_profile": {
            "age": 10,  # Invalid age
            "income_lakhs": -5,  # Invalid income
            "monthly_spend": 35000,
            "credit_score": 750
        }
    }
    
    response = client.post("/api/v1/recommend", json=request_data)
    assert response.status_code == 422  # Validation error