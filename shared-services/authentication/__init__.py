"""Authentication service for IA2GOOD platform"""

from .jwt_handler import create_access_token, verify_token
from .password import hash_password, verify_password
from .oauth2 import get_current_user

__all__ = [
    "create_access_token",
    "verify_token",
    "hash_password",
    "verify_password",
    "get_current_user",
]
