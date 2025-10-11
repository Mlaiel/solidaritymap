#!/usr/bin/env python3
"""
Generate JWT tokens for IA2GOOD module testing
Uses the correct secret key from the service
"""
import jwt
import sys
from datetime import datetime, timedelta

# Same secret as in ia2good/services/auth_service.py
JWT_SECRET = "CHANGE_THIS_IN_PRODUCTION_ia2good_secret_key_2024"
JWT_ALGORITHM = "HS256"

def generate_token(user_id: str, email: str, roles: list, name: str = None, duration_hours: int = 24):
    """Generate a real JWT token for IA2GOOD"""
    
    payload = {
        "sub": user_id,  # Subject (user ID)
        "user_id": user_id,
        "email": email,
        "roles": roles,  # IA2GOOD uses 'roles' (plural) not 'role'
        "name": name or f"Test User {user_id[:8]}",
        "iat": datetime.utcnow(),  # Issued at
        "exp": datetime.utcnow() + timedelta(hours=duration_hours)  # Expiration
    }
    
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token


def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_ia2good_token.py <role> [user_id]")
        print("Roles: volunteer, user, admin, moderator")
        sys.exit(1)
    
    role = sys.argv[1].lower()
    user_id = sys.argv[2] if len(sys.argv) > 2 else None
    
    # Pre-defined users for different roles
    users = {
        "volunteer": {
            "id": user_id or "55555555-5555-5555-5555-555555555555",
            "email": "volunteer@ia2good.org",
            "roles": ["volunteer", "user"],
            "name": "Volunteer Test"
        },
        "user": {
            "id": user_id or "66666666-6666-6666-6666-666666666666",
            "email": "user@ia2good.org",
            "roles": ["user"],
            "name": "User Test"
        },
        "admin": {
            "id": user_id or "77777777-7777-7777-7777-777777777777",
            "email": "admin@ia2good.org",
            "roles": ["admin", "moderator", "user"],
            "name": "Admin Test"
        },
        "moderator": {
            "id": user_id or "88888888-8888-8888-8888-888888888888",
            "email": "moderator@ia2good.org",
            "roles": ["moderator", "user"],
            "name": "Moderator Test"
        }
    }
    
    if role not in users:
        print(f"Invalid role: {role}")
        print("Valid roles: volunteer, user, admin, moderator")
        sys.exit(1)
    
    user = users[role]
    token = generate_token(user["id"], user["email"], user["roles"], user["name"])
    
    # Print just the token for easy use in scripts
    print(token)


if __name__ == "__main__":
    main()
