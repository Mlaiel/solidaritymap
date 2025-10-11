#!/usr/bin/env python3
"""
Generate JWT tokens for testing
Real JWT implementation - NO MOCKS!
"""
import jwt
import json
import sys
from datetime import datetime, timedelta
from uuid import uuid4

# Same secret as in the services
JWT_SECRET = "your-secret-key-change-in-production"
JWT_ALGORITHM = "HS256"

def generate_token(user_id: str, email: str, role: str, name: str, duration_hours: int = 24):
    """Generate a real JWT token"""
    
    payload = {
        "sub": user_id,  # Subject (user ID)
        "user_id": user_id,
        "email": email,
        "role": role,
        "name": name,
        "verified": True,
        "permissions": ["read", "write"] if role != "admin" else ["admin"],
        "iat": datetime.utcnow(),  # Issued at
        "exp": datetime.utcnow() + timedelta(hours=duration_hours)  # Expiration
    }
    
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token


def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_jwt_token.py <role>")
        print("Roles: patient, doctor, admin, pharmacist, volunteer")
        sys.exit(1)
    
    role = sys.argv[1].lower()
    
    # Generate different users based on role
    users = {
        "patient": {
            "id": "11111111-1111-1111-1111-111111111111",
            "email": "patient@medcare.com",
            "name": "Patient Test"
        },
        "doctor": {
            "id": "22222222-2222-2222-2222-222222222222",
            "email": "doctor@medcare.com",
            "name": "Dr. Test"
        },
        "admin": {
            "id": "33333333-3333-3333-3333-333333333333",
            "email": "admin@medcare.com",
            "name": "Admin Test"
        },
        "pharmacist": {
            "id": "44444444-4444-4444-4444-444444444444",
            "email": "pharmacist@medcare.com",
            "name": "Pharmacist Test"
        },
        "pharmacy": {
            "id": "44444444-4444-4444-4444-444444444444",
            "email": "pharmacist@medcare.com",
            "name": "Pharmacist Test"
        },
        "volunteer": {
            "id": "55555555-5555-5555-5555-555555555555",
            "email": "volunteer@medcare.com",
            "name": "Volunteer Test"
        }
    }
    
    if role not in users:
        print(f"Invalid role: {role}")
        print("Valid roles: patient, doctor, admin, pharmacist, volunteer")
        sys.exit(1)
    
    user = users[role]
    token = generate_token(user["id"], user["email"], role, user["name"])
    
    # Print just the token for easy use in scripts
    print(token)


if __name__ == "__main__":
    main()
