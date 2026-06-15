"""Test configuration and fixtures"""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from fastapi.testclient import TestClient

from app.main import app, create_app
from app.database import Base, get_db
from app.config import Settings, get_settings


# Test database setup
@pytest.fixture(scope="session")
def test_settings():
    """Override settings for testing"""
    return Settings(
        PYTHON_ENV="testing",
        DEBUG=True,
        DATABASE_URL="sqlite:///./test_db.db",
        SECRET_KEY="test-secret-key-for-testing-only",
        REDIS_ENABLED=False,
        SCHEDULER_ENABLED=False,
    )


@pytest.fixture(scope="session")
def test_db_engine(test_settings):
    """Create test database engine"""
    engine = create_engine(
        test_settings.DATABASE_URL,
        connect_args={"check_same_thread": False},
    )
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_db_session(test_db_engine):
    """Create test database session"""
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_db_engine
    )
    db = TestingSessionLocal()
    yield db
    db.close()


@pytest.fixture
def override_get_db(test_db_session):
    """Override get_db dependency"""
    def _override_get_db():
        yield test_db_session
    
    return _override_get_db


@pytest.fixture
def client(override_get_db, test_settings):
    """Create test client"""
    app.dependency_overrides[get_db] = override_get_db
    
    def _get_settings():
        return test_settings
    
    app.dependency_overrides[get_settings] = _get_settings
    
    yield TestClient(app)
    
    app.dependency_overrides.clear()


@pytest.fixture
def auth_headers(client):
    """Get authentication headers"""
    # This would be implemented based on your auth implementation
    return {"Authorization": "Bearer test-token"}
