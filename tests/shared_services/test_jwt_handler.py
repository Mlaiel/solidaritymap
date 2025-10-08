"""
Unit tests for JWT Handler
Tests token creation, validation, and refresh functionality
"""
import pytest
from datetime import datetime, timedelta
import jwt
from jwt.exceptions import InvalidTokenError
import sys
import os

# Add shared-services to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../shared-services'))

from authentication.jwt_handler import JWTHandler


class TestJWTHandler:
    """Test suite for JWTHandler class"""
    
    def test_init(self, mock_env_vars):
        """Test JWTHandler initialization"""
        handler = JWTHandler()
        assert handler.secret_key == 'test-secret-key-for-testing-only'
        assert handler.algorithm == 'HS256'
        assert handler.access_token_expire_minutes == 30
        assert handler.refresh_token_expire_days == 7
    
    def test_create_access_token(self, mock_env_vars, sample_user_id, sample_email, sample_roles):
        """Test access token creation"""
        handler = JWTHandler()
        token = handler.create_access_token(
            user_id=sample_user_id,
            email=sample_email,
            roles=sample_roles
        )
        
        assert token is not None
        assert isinstance(token, str)
        
        # Decode and verify token contents
        decoded = jwt.decode(token, handler.secret_key, algorithms=[handler.algorithm])
        assert decoded['sub'] == sample_user_id
        assert decoded['email'] == sample_email
        assert decoded['roles'] == sample_roles
        assert decoded['type'] == 'access'
        assert 'exp' in decoded
        assert 'iat' in decoded
    
    def test_create_access_token_with_additional_claims(self, mock_env_vars, sample_user_id, sample_email):
        """Test access token creation with additional claims"""
        handler = JWTHandler()
        additional_claims = {'module': 'ia2good', 'permissions': ['read', 'write']}
        
        token = handler.create_access_token(
            user_id=sample_user_id,
            email=sample_email,
            additional_claims=additional_claims
        )
        
        decoded = jwt.decode(token, handler.secret_key, algorithms=[handler.algorithm])
        assert decoded['module'] == 'ia2good'
        assert decoded['permissions'] == ['read', 'write']
    
    def test_create_refresh_token(self, mock_env_vars, sample_user_id):
        """Test refresh token creation"""
        handler = JWTHandler()
        token = handler.create_refresh_token(user_id=sample_user_id)
        
        assert token is not None
        assert isinstance(token, str)
        
        # Decode and verify token contents
        decoded = jwt.decode(token, handler.secret_key, algorithms=[handler.algorithm])
        assert decoded['sub'] == sample_user_id
        assert decoded['type'] == 'refresh'
        assert 'exp' in decoded
        assert 'iat' in decoded
    
    def test_verify_token_valid(self, mock_env_vars, sample_user_id, sample_email):
        """Test token verification with valid token"""
        handler = JWTHandler()
        token = handler.create_access_token(
            user_id=sample_user_id,
            email=sample_email
        )
        
        payload = handler.verify_token(token)
        assert payload is not None
        assert payload['sub'] == sample_user_id
        assert payload['email'] == sample_email
    
    def test_verify_token_expired(self, mock_env_vars, sample_user_id):
        """Test token verification with expired token"""
        handler = JWTHandler()
        
        # Create an expired token
        expire = datetime.utcnow() - timedelta(minutes=1)
        to_encode = {
            'sub': sample_user_id,
            'exp': expire,
            'iat': datetime.utcnow() - timedelta(minutes=2),
            'type': 'access'
        }
        expired_token = jwt.encode(to_encode, handler.secret_key, algorithm=handler.algorithm)
        
        payload = handler.verify_token(expired_token)
        assert payload is None
    
    def test_verify_token_invalid(self, mock_env_vars):
        """Test token verification with invalid token"""
        handler = JWTHandler()
        
        # Invalid token
        invalid_token = "invalid.token.here"
        payload = handler.verify_token(invalid_token)
        assert payload is None
    
    def test_verify_token_wrong_secret(self, mock_env_vars, sample_user_id):
        """Test token verification with wrong secret"""
        handler = JWTHandler()
        
        # Create token with different secret
        wrong_secret = "wrong-secret-key"
        to_encode = {
            'sub': sample_user_id,
            'exp': datetime.utcnow() + timedelta(minutes=30),
            'type': 'access'
        }
        token = jwt.encode(to_encode, wrong_secret, algorithm=handler.algorithm)
        
        payload = handler.verify_token(token)
        assert payload is None
    
    def test_decode_token_without_verification(self, mock_env_vars, sample_user_id, sample_email):
        """Test token decoding without verification"""
        handler = JWTHandler()
        token = handler.create_access_token(
            user_id=sample_user_id,
            email=sample_email
        )
        
        payload = handler.decode_token_without_verification(token)
        assert payload is not None
        assert payload['sub'] == sample_user_id
        assert payload['email'] == sample_email
    
    def test_refresh_access_token(self, mock_env_vars, sample_user_id, sample_email, sample_roles):
        """Test refreshing access token using refresh token"""
        handler = JWTHandler()
        refresh_token = handler.create_refresh_token(user_id=sample_user_id)
        
        new_access_token = handler.refresh_access_token(
            refresh_token=refresh_token,
            email=sample_email,
            roles=sample_roles
        )
        
        assert new_access_token is not None
        decoded = jwt.decode(new_access_token, handler.secret_key, algorithms=[handler.algorithm])
        assert decoded['sub'] == sample_user_id
        assert decoded['type'] == 'access'
    
    def test_refresh_access_token_invalid_refresh_token(self, mock_env_vars, sample_email):
        """Test refresh with invalid refresh token"""
        handler = JWTHandler()
        
        result = handler.refresh_access_token(
            refresh_token="invalid.token",
            email=sample_email,
            roles=[]
        )
        
        assert result is None
    
    def test_token_expiration_times(self, mock_env_vars, sample_user_id):
        """Test that tokens have correct expiration times"""
        handler = JWTHandler()
        
        # Test access token expiration
        access_token = handler.create_access_token(user_id=sample_user_id, email="test@test.com")
        access_decoded = jwt.decode(access_token, handler.secret_key, algorithms=[handler.algorithm])
        access_exp = datetime.fromtimestamp(access_decoded['exp'])
        access_iat = datetime.fromtimestamp(access_decoded['iat'])
        access_diff = (access_exp - access_iat).total_seconds() / 60
        assert abs(access_diff - 30) < 1  # Should be ~30 minutes
        
        # Test refresh token expiration
        refresh_token = handler.create_refresh_token(user_id=sample_user_id)
        refresh_decoded = jwt.decode(refresh_token, handler.secret_key, algorithms=[handler.algorithm])
        refresh_exp = datetime.fromtimestamp(refresh_decoded['exp'])
        refresh_iat = datetime.fromtimestamp(refresh_decoded['iat'])
        refresh_diff = (refresh_exp - refresh_iat).total_seconds() / 86400
        assert abs(refresh_diff - 7) < 1  # Should be ~7 days
