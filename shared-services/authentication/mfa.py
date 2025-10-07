"""Multi-Factor Authentication (2FA) implementation using TOTP"""

import pyotp
import qrcode
from io import BytesIO
import base64
from typing import Tuple


def generate_totp_secret() -> str:
    """
    Generate a new TOTP secret key
    
    Returns:
        Base32 encoded secret key
    """
    return pyotp.random_base32()


def generate_qr_code(secret: str, user_email: str, issuer_name: str = "IA2GOOD") -> str:
    """
    Generate QR code for TOTP setup
    
    Args:
        secret: TOTP secret key
        user_email: User's email address
        issuer_name: Name of the issuing application
        
    Returns:
        Base64 encoded QR code image
    """
    # Create provisioning URI
    totp = pyotp.TOTP(secret)
    provisioning_uri = totp.provisioning_uri(
        name=user_email,
        issuer_name=issuer_name
    )
    
    # Generate QR code
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(provisioning_uri)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Convert to base64
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    
    return img_str


def verify_totp_token(secret: str, token: str) -> bool:
    """
    Verify a TOTP token
    
    Args:
        secret: TOTP secret key
        token: 6-digit TOTP token to verify
        
    Returns:
        True if token is valid, False otherwise
    """
    totp = pyotp.TOTP(secret)
    return totp.verify(token, valid_window=1)


def generate_backup_codes(count: int = 10) -> list[str]:
    """
    Generate backup codes for account recovery
    
    Args:
        count: Number of backup codes to generate
        
    Returns:
        List of backup codes
    """
    return [pyotp.random_base32()[:8] for _ in range(count)]
