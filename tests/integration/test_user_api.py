"""Tests de integración para la API de usuarios."""

import pytest
from fastapi.testclient import TestClient


class TestUserAPI:
    """Tests de integración para endpoints de usuarios."""
    
    def test_create_user_success(self, client: TestClient, sample_user_data):
        """Test crear usuario exitosamente."""
        response = client.post("/api/v1/users/", json=sample_user_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == sample_user_data["email"]
        assert data["name"] == sample_user_data["name"]
        assert data["is_active"] is True
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
    
    def test_create_user_invalid_email(self, client: TestClient):
        """Test crear usuario con email inválido."""
        invalid_data = {
            "email": "invalid-email",
            "name": "Usuario Test"
        }
        
        response = client.post("/api/v1/users/", json=invalid_data)
        assert response.status_code == 422  # Validation error
    
    def test_create_user_missing_fields(self, client: TestClient):
        """Test crear usuario con campos faltantes."""
        incomplete_data = {"email": "test@example.com"}
        
        response = client.post("/api/v1/users/", json=incomplete_data)
        assert response.status_code == 422  # Validation error
    
    def test_get_user_not_found(self, client: TestClient):
        """Test obtener usuario que no existe."""
        fake_id = "123e4567-e89b-12d3-a456-426614174000"
        response = client.get(f"/api/v1/users/{fake_id}")
        
        assert response.status_code == 404
    
    def test_get_users_list(self, client: TestClient):
        """Test obtener lista de usuarios."""
        response = client.get("/api/v1/users/")
        
        assert response.status_code == 200
        data = response.json()
        assert "users" in data
        assert "total" in data
        assert "skip" in data
        assert "limit" in data
        assert isinstance(data["users"], list)
    
    def test_health_check(self, client: TestClient):
        """Test endpoint de salud."""
        response = client.get("/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "app_name" in data
        assert "version" in data
        assert "environment" in data
