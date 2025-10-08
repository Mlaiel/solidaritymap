"""
Pytest configuration and fixtures for shared services tests
"""
import pytest
import os
from unittest.mock import Mock, MagicMock
from datetime import datetime, timedelta


@pytest.fixture
def mock_env_vars(monkeypatch):
    """Set up mock environment variables for testing"""
    monkeypatch.setenv('SECRET_KEY', 'test-secret-key-for-testing-only')
    monkeypatch.setenv('JWT_ALGORITHM', 'HS256')
    monkeypatch.setenv('JWT_ACCESS_TOKEN_EXPIRE_MINUTES', '30')
    monkeypatch.setenv('JWT_REFRESH_TOKEN_EXPIRE_DAYS', '7')
    monkeypatch.setenv('APP_NAME', 'IA2GOOD-TEST')
    monkeypatch.setenv('ENABLE_2FA', 'true')
    monkeypatch.setenv('AWS_ACCESS_KEY_ID', 'test-access-key')
    monkeypatch.setenv('AWS_SECRET_ACCESS_KEY', 'test-secret-key')
    monkeypatch.setenv('S3_BUCKET_NAME', 'test-bucket')
    monkeypatch.setenv('S3_ENDPOINT_URL', 'http://localhost:9000')
    monkeypatch.setenv('REDIS_URL', 'redis://localhost:6379')
    monkeypatch.setenv('OPENAI_API_KEY', 'test-openai-key')
    monkeypatch.setenv('ANTHROPIC_API_KEY', 'test-anthropic-key')


@pytest.fixture
def sample_user_id():
    """Sample user ID for testing"""
    return "user-123-test-id"


@pytest.fixture
def sample_email():
    """Sample email for testing"""
    return "test@ia2good.com"


@pytest.fixture
def sample_roles():
    """Sample roles for testing"""
    return ["user", "ia2good_user"]


@pytest.fixture
def mock_redis():
    """Mock Redis client"""
    mock = MagicMock()
    mock.get.return_value = None
    mock.set.return_value = True
    mock.delete.return_value = True
    mock.exists.return_value = False
    return mock


@pytest.fixture
def mock_s3_client():
    """Mock S3/MinIO client"""
    mock = MagicMock()
    mock.upload_fileobj.return_value = None
    mock.generate_presigned_url.return_value = "https://test-bucket.s3.amazonaws.com/test-file.jpg"
    mock.head_object.return_value = {'ContentLength': 1024, 'ContentType': 'image/jpeg'}
    mock.delete_object.return_value = {'DeleteMarker': True}
    return mock


@pytest.fixture
def sample_file_content():
    """Sample file content for testing"""
    return b"This is a test file content"


@pytest.fixture
def mock_notification_providers():
    """Mock notification service providers"""
    return {
        'push': MagicMock(),
        'sms': MagicMock(),
        'email': MagicMock(),
        'websocket': MagicMock()
    }
