"""
Multi-Factor Authentication (2FA) using TOTP.
"""
import pyotp
import qrcode
import io
import base64
from typing import Tuple


def generate_totp_secret() -> str:
    """
    Generate a new TOTP secret key.
    
    Returns:
        Base32-encoded secret string
    """
    return pyotp.random_base32()


def generate_totp_uri(secret: str, user_email: str, issuer: str = "IA2GOOD") -> str:
    """
    Generate TOTP provisioning URI for QR code.
    
    Args:
        secret: TOTP secret key
        user_email: User's email address
        issuer: Application name
        
    Returns:
        TOTP provisioning URI
    """
    totp = pyotp.TOTP(secret)
    return totp.provisioning_uri(name=user_email, issuer_name=issuer)


def generate_qr_code(uri: str) -> str:
    """
    Generate QR code image from TOTP URI.
    
    Args:
        uri: TOTP provisioning URI
        
    Returns:
        Base64-encoded QR code image
    """
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(uri)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Convert to base64
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    img_str = base64.b64encode(buffer.getvalue()).decode()
    
    return f"data:image/png;base64,{img_str}"


def verify_totp_code(secret: str, code: str) -> bool:
    """
    Verify a TOTP code.
    
    Args:
        secret: TOTP secret key
        code: 6-digit TOTP code from user
        
    Returns:
        True if code is valid, False otherwise
    """
    totp = pyotp.TOTP(secret)
    return totp.verify(code, valid_window=1)  # Allow 1 time step before/after


def generate_backup_codes(count: int = 10) -> list[str]:
    """
    Generate backup codes for 2FA recovery.
    
    Args:
        count: Number of backup codes to generate
        
    Returns:
        List of backup codes
    """
    import secrets
    return [secrets.token_hex(4).upper() for _ in range(count)]


def setup_2fa(user_email: str) -> Tuple[str, str, list[str]]:
    """
    Setup 2FA for a user.
    
    Args:
        user_email: User's email address
        
    Returns:
        Tuple of (secret, qr_code_data_uri, backup_codes)
    """
    secret = generate_totp_secret()
    uri = generate_totp_uri(secret, user_email)
    qr_code = generate_qr_code(uri)
    backup_codes = generate_backup_codes()
    
    return secret, qr_code, backup_codes
