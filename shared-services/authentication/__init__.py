"""
Authentication service package.
"""
from shared_services.authentication.jwt_handler import (
    create_access_token,
    create_refresh_token,
    verify_token,
    get_user_id_from_token
)
from shared_services.authentication.password import (
    hash_password,
    verify_password,
    needs_rehash
)
from shared_services.authentication.oauth2 import (
    oauth2_scheme,
    get_current_user,
    get_current_active_user,
    get_optional_current_user
)
from shared_services.authentication.mfa import (
    generate_totp_secret,
    verify_totp_code,
    setup_2fa,
    generate_backup_codes
)
from shared_services.authentication.rbac import (
    require_role,
    require_module_access,
    require_permission,
    has_role,
    has_module_access,
    has_permission
)

__all__ = [
    # JWT
    "create_access_token",
    "create_refresh_token",
    "verify_token",
    "get_user_id_from_token",
    # Password
    "hash_password",
    "verify_password",
    "needs_rehash",
    # OAuth2
    "oauth2_scheme",
    "get_current_user",
    "get_current_active_user",
    "get_optional_current_user",
    # MFA
    "generate_totp_secret",
    "verify_totp_code",
    "setup_2fa",
    "generate_backup_codes",
    # RBAC
    "require_role",
    "require_module_access",
    "require_permission",
    "has_role",
    "has_module_access",
    "has_permission",
]
