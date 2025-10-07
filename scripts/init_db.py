"""Database initialization script"""

import os
import sys
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import logging

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from microservices.shared.database import Base, engine, check_db_connection
from microservices.shared.models import User

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def init_database():
    """Initialize database with tables and extensions"""
    logger.info("Initializing database...")
    
    # Check connection
    if not check_db_connection():
        logger.error("Cannot connect to database")
        sys.exit(1)
    
    # Create PostgreSQL extensions
    with engine.connect() as conn:
        logger.info("Creating PostgreSQL extensions...")
        
        try:
            conn.execute(text('CREATE EXTENSION IF NOT EXISTS "uuid-ossp"'))
            conn.execute(text('CREATE EXTENSION IF NOT EXISTS "postgis"'))
            conn.execute(text('CREATE EXTENSION IF NOT EXISTS "postgis_topology"'))
            conn.execute(text('CREATE EXTENSION IF NOT EXISTS "pg_trgm"'))
            conn.execute(text('CREATE EXTENSION IF NOT EXISTS "unaccent"'))
            conn.commit()
            logger.info("✅ Extensions created successfully")
        except Exception as e:
            logger.error(f"Error creating extensions: {e}")
            logger.info("Note: Some extensions may require superuser privileges")
    
    # Create all tables
    logger.info("Creating database tables...")
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("✅ Tables created successfully")
    except Exception as e:
        logger.error(f"Error creating tables: {e}")
        sys.exit(1)
    
    logger.info("✅ Database initialization complete!")


def seed_data():
    """Seed database with initial data"""
    logger.info("Seeding database with initial data...")
    
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        # Check if admin user exists
        admin = db.query(User).filter(User.email == "admin@ia2good.com").first()
        
        if not admin:
            from shared_services.authentication.password import hash_password
            
            admin = User(
                email="admin@ia2good.com",
                password_hash=hash_password("admin123"),
                full_name="Admin User",
                status="active",
                email_verified=True,
            )
            db.add(admin)
            db.commit()
            logger.info("✅ Admin user created (email: admin@ia2good.com, password: admin123)")
        else:
            logger.info("Admin user already exists")
        
        logger.info("✅ Data seeding complete!")
        
    except Exception as e:
        logger.error(f"Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Initialize IA2GOOD database")
    parser.add_argument("--seed", action="store_true", help="Seed database with initial data")
    args = parser.parse_args()
    
    init_database()
    
    if args.seed:
        seed_data()
