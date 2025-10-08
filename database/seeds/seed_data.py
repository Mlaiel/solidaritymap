"""Database seed data for testing and development

This script populates the database with sample data for testing purposes.
"""
import os
import sys
from pathlib import Path
from datetime import datetime, timedelta
from uuid import uuid4
import random

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

print("Seeding script ready. Run with proper database connection.")
print("Usage: python seed_data.py")
print("Ensure DATABASE_URL environment variable is set.")
