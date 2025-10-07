#!/usr/bin/env python3
"""
Validate infrastructure setup and configuration.
"""
import os
import sys
from pathlib import Path

def check_file_exists(path, name):
    """Check if a file exists."""
    if Path(path).exists():
        print(f"✓ {name}")
        return True
    else:
        print(f"✗ {name} - Missing: {path}")
        return False

def check_directory_exists(path, name):
    """Check if a directory exists."""
    if Path(path).is_dir():
        print(f"✓ {name}")
        return True
    else:
        print(f"✗ {name} - Missing: {path}")
        return False

def main():
    """Run validation checks."""
    print("🔍 Validating IA2GOOD Infrastructure...\n")
    
    checks_passed = 0
    checks_failed = 0
    
    print("📁 Checking Directory Structure:")
    dirs = [
        ("microservices/shared", "Shared microservices"),
        ("microservices/ia2good", "IA2GOOD module"),
        ("microservices/guardian_agent", "Guardian Agent module"),
        ("microservices/eduverify", "EduVerify module"),
        ("microservices/medcare_ai", "MedCare AI module"),
        ("shared-services/authentication", "Authentication service"),
        ("shared-services/notifications", "Notification service"),
        ("shared-services/file_storage", "File storage service"),
        ("shared-services/ai_orchestration", "AI orchestration service"),
        ("infrastructure/docker", "Docker configuration"),
        ("database/migrations/alembic", "Alembic migrations"),
    ]
    
    for path, name in dirs:
        if check_directory_exists(path, name):
            checks_passed += 1
        else:
            checks_failed += 1
    
    print("\n📄 Checking Configuration Files:")
    files = [
        ("requirements.txt", "Python dependencies"),
        (".env.example", "Environment variables template"),
        ("alembic.ini", "Alembic configuration"),
        ("infrastructure/docker/docker-compose.yml", "Docker Compose"),
        ("infrastructure/docker/Dockerfile.backend", "Backend Dockerfile"),
        ("infrastructure/docker/Dockerfile.frontend", "Frontend Dockerfile"),
        (".github/workflows/ci-backend.yml", "Backend CI workflow"),
        (".github/workflows/ci-frontend.yml", "Frontend CI workflow"),
        ("scripts/setup.sh", "Setup script"),
    ]
    
    for path, name in files:
        if check_file_exists(path, name):
            checks_passed += 1
        else:
            checks_failed += 1
    
    print("\n🐍 Checking Python Modules:")
    modules = [
        ("microservices/shared/database.py", "Database configuration"),
        ("microservices/shared/models/user.py", "User model"),
        ("shared-services/authentication/jwt_handler.py", "JWT handler"),
        ("shared-services/authentication/password.py", "Password utilities"),
        ("shared-services/authentication/oauth2.py", "OAuth2 configuration"),
        ("shared-services/authentication/mfa.py", "MFA implementation"),
        ("shared-services/authentication/rbac.py", "RBAC utilities"),
        ("shared-services/notifications/email_service.py", "Email service"),
        ("shared-services/notifications/sms_service.py", "SMS service"),
        ("shared-services/notifications/push_service.py", "Push service"),
        ("shared-services/file_storage/s3_handler.py", "S3 handler"),
        ("shared-services/file_storage/file_validator.py", "File validator"),
        ("shared-services/ai_orchestration/llm_router.py", "LLM router"),
    ]
    
    for path, name in modules:
        if check_file_exists(path, name):
            checks_passed += 1
        else:
            checks_failed += 1
    
    print("\n" + "="*60)
    print(f"Total Checks: {checks_passed + checks_failed}")
    print(f"✓ Passed: {checks_passed}")
    print(f"✗ Failed: {checks_failed}")
    print("="*60)
    
    if checks_failed == 0:
        print("\n✅ Infrastructure validation passed!")
        print("You can proceed with running the services.")
        return 0
    else:
        print("\n❌ Infrastructure validation failed!")
        print("Please fix the missing files/directories before proceeding.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
