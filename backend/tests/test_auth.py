"""Authentication tests"""
import pytest
from fastapi import status
from tests.constants import (
    AUTH_ENDPOINTS,
    TEST_USER_ADMIN,
    TEST_USER_ENGINEER,
)


class TestAuthentication:
    """Test authentication endpoints"""
    
    def test_register_user(self, client):
        """Test user registration"""
        response = client.post(
            AUTH_ENDPOINTS["REGISTER"],
            json={
                "username": "newuser",
                "email": "newuser@test.com",
                "password": "NewUser123!",
                "first_name": "New",
                "last_name": "User",
            }
        )
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["username"] == "newuser"
        assert data["email"] == "newuser@test.com"
    
    def test_register_duplicate_username(self, client):
        """Test registration with duplicate username"""
        # First registration
        client.post(
            AUTH_ENDPOINTS["REGISTER"],
            json={
                "username": "duplicateuser",
                "email": "duplicate1@test.com",
                "password": "DuplicateUser123!",
            }
        )
        
        # Second registration with same username
        response = client.post(
            AUTH_ENDPOINTS["REGISTER"],
            json={
                "username": "duplicateuser",
                "email": "duplicate2@test.com",
                "password": "DuplicateUser123!",
            }
        )
        assert response.status_code == status.HTTP_409_CONFLICT
    
    def test_register_weak_password(self, client):
        """Test registration with weak password"""
        response = client.post(
            AUTH_ENDPOINTS["REGISTER"],
            json={
                "username": "weakpassworduser",
                "email": "weakpass@test.com",
                "password": "weak",  # Too weak
            }
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    
    def test_login_user(self, client):
        """Test user login"""
        # Register user
        client.post(
            AUTH_ENDPOINTS["REGISTER"],
            json={
                "username": "loginuser",
                "email": "loginuser@test.com",
                "password": "LoginUser123!",
            }
        )
        
        # Login
        response = client.post(
            AUTH_ENDPOINTS["LOGIN"],
            json={
                "username": "loginuser",
                "password": "LoginUser123!",
            }
        )
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert "access_token" in data
        assert "refresh_token" in data
        assert data["token_type"] == "bearer"
    
    def test_login_invalid_credentials(self, client):
        """Test login with invalid credentials"""
        response = client.post(
            AUTH_ENDPOINTS["LOGIN"],
            json={
                "username": "nonexistent",
                "password": "wrongpassword",
            }
        )
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
