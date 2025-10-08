"""
Unit tests for MFA Handler
Tests TOTP, QR code generation, and verification
"""
import pytest
import pyotp
import base64
import sys
import os

# Add shared-services to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../shared-services'))

from authentication.mfa import MFAHandler


class TestMFAHandler:
    """Test suite for MFAHandler class"""
    
    def test_init(self, mock_env_vars):
        """Test MFAHandler initialization"""
        handler = MFAHandler()
        assert handler.issuer_name == 'IA2GOOD-TEST'
        assert handler.enable_2fa is True
    
    def test_generate_secret(self, mock_env_vars):
        """Test secret generation"""
        handler = MFAHandler()
        secret = handler.generate_secret()
        
        assert secret is not None
        assert isinstance(secret, str)
        assert len(secret) == 32  # pyotp generates 32 character base32 secrets
    
    def test_get_totp_uri(self, mock_env_vars, sample_email):
        """Test TOTP URI generation"""
        handler = MFAHandler()
        secret = handler.generate_secret()
        uri = handler.get_totp_uri(secret, sample_email)
        
        assert uri is not None
        assert uri.startswith('otpauth://totp/')
        assert sample_email in uri
        assert handler.issuer_name in uri
        assert secret in uri
    
    def test_generate_qr_code(self, mock_env_vars, sample_email):
        """Test QR code generation"""
        handler = MFAHandler()
        secret = handler.generate_secret()
        qr_code_base64 = handler.generate_qr_code(secret, sample_email)
        
        assert qr_code_base64 is not None
        assert isinstance(qr_code_base64, str)
        
        # Verify it's valid base64
        try:
            decoded = base64.b64decode(qr_code_base64)
            assert len(decoded) > 0
        except Exception as e:
            pytest.fail(f"QR code is not valid base64: {e}")
    
    def test_verify_totp_valid(self, mock_env_vars):
        """Test TOTP verification with valid code"""
        handler = MFAHandler()
        secret = handler.generate_secret()
        
        # Generate a valid TOTP code
        totp = pyotp.TOTP(secret)
        code = totp.now()
        
        is_valid = handler.verify_totp(secret, code)
        assert is_valid is True
    
    def test_verify_totp_invalid(self, mock_env_vars):
        """Test TOTP verification with invalid code"""
        handler = MFAHandler()
        secret = handler.generate_secret()
        
        # Use an obviously invalid code
        invalid_code = "000000"
        
        is_valid = handler.verify_totp(secret, invalid_code)
        assert is_valid is False
    
    def test_verify_totp_expired(self, mock_env_vars):
        """Test TOTP verification with expired code"""
        handler = MFAHandler()
        secret = handler.generate_secret()
        
        # Generate code from 2 periods ago (expired)
        totp = pyotp.TOTP(secret)
        # This will likely fail as TOTP codes expire quickly
        # We test with a very old timestamp
        import time
        old_time = int(time.time()) - 120  # 2 minutes ago
        old_code = totp.at(old_time)
        
        is_valid = handler.verify_totp(secret, old_code)
        # Should be invalid as it's too old
        assert is_valid is False
    
    def test_generate_backup_codes(self, mock_env_vars):
        """Test backup codes generation"""
        handler = MFAHandler()
        backup_codes = handler.generate_backup_codes()
        
        assert backup_codes is not None
        assert isinstance(backup_codes, list)
        assert len(backup_codes) == 10  # Should generate 10 backup codes
        
        # Each backup code should be a string
        for code in backup_codes:
            assert isinstance(code, str)
            assert len(code) == 8  # Backup codes are 8 characters
    
    def test_verify_backup_code_valid(self, mock_env_vars):
        """Test backup code verification with valid code"""
        handler = MFAHandler()
        backup_codes = handler.generate_backup_codes()
        hashed_codes = handler.hash_backup_codes(backup_codes)
        
        # Verify the first backup code
        is_valid = handler.verify_backup_code(backup_codes[0], hashed_codes)
        assert is_valid is True
    
    def test_verify_backup_code_invalid(self, mock_env_vars):
        """Test backup code verification with invalid code"""
        handler = MFAHandler()
        backup_codes = handler.generate_backup_codes()
        hashed_codes = handler.hash_backup_codes(backup_codes)
        
        # Verify with wrong code
        is_valid = handler.verify_backup_code("wrongcode", hashed_codes)
        assert is_valid is False
    
    def test_backup_codes_uniqueness(self, mock_env_vars):
        """Test that backup codes are unique"""
        handler = MFAHandler()
        backup_codes = handler.generate_backup_codes()
        
        # Check uniqueness
        assert len(backup_codes) == len(set(backup_codes))
    
    def test_hash_backup_codes(self, mock_env_vars):
        """Test backup codes hashing"""
        handler = MFAHandler()
        backup_codes = handler.generate_backup_codes()
        hashed_codes = handler.hash_backup_codes(backup_codes)
        
        assert hashed_codes is not None
        assert isinstance(hashed_codes, list)
        assert len(hashed_codes) == len(backup_codes)
        
        # Hashed codes should be different from original
        for original, hashed in zip(backup_codes, hashed_codes):
            assert original != hashed
            assert len(hashed) > len(original)  # Hashes are longer
    
    def test_remove_used_backup_code(self, mock_env_vars):
        """Test removing used backup code from list"""
        handler = MFAHandler()
        backup_codes = handler.generate_backup_codes()
        hashed_codes = handler.hash_backup_codes(backup_codes)
        
        # Use first backup code
        used_code = backup_codes[0]
        
        # Remove it
        remaining_codes = handler.remove_used_backup_code(used_code, hashed_codes)
        
        assert len(remaining_codes) == len(hashed_codes) - 1
        
        # Verify the used code is no longer valid
        is_valid = handler.verify_backup_code(used_code, remaining_codes)
        assert is_valid is False
    
    def test_mfa_disabled(self, monkeypatch):
        """Test MFA when disabled"""
        monkeypatch.setenv('ENABLE_2FA', 'false')
        monkeypatch.setenv('APP_NAME', 'IA2GOOD-TEST')
        
        handler = MFAHandler()
        assert handler.enable_2fa is False
