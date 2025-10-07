"""User model"""

from sqlalchemy import Column, String, Boolean, DateTime, Integer
from sqlalchemy.dialects.postgresql import UUID
import uuid
from ..database import Base
from .base import BaseModel


class User(Base, BaseModel):
    """User model for all modules"""
    
    __tablename__ = "users"
    
    email = Column(String(255), unique=True, nullable=False, index=True)
    phone = Column(String(20), index=True)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    avatar_url = Column(String)
    bio = Column(String)
    language = Column(String(10), default="fr")
    timezone = Column(String(50), default="UTC")
    status = Column(String(20), default="active", nullable=False, index=True)
    
    # Verification flags
    email_verified = Column(Boolean, default=False)
    phone_verified = Column(Boolean, default=False)
    
    # Terms and conditions
    terms_accepted = Column(Boolean, default=False)
    terms_accepted_at = Column(DateTime(timezone=True))
    
    # Login tracking
    last_login_at = Column(DateTime(timezone=True))
    login_count = Column(Integer, default=0)
    
    # Soft delete
    deleted_at = Column(DateTime(timezone=True))
    
    def __repr__(self):
        return f"<User(id={self.id}, email={self.email})>"
    
    def is_active(self) -> bool:
        """Check if user is active"""
        return self.status == "active" and self.deleted_at is None
    
    def is_verified(self) -> bool:
        """Check if user email is verified"""
        return self.email_verified
