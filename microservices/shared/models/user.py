"""
User model - shared across all modules.
"""
from sqlalchemy import Column, String, Boolean, Integer, DateTime, Text, CheckConstraint
from sqlalchemy.orm import relationship
from microservices.shared.database import Base
from microservices.shared.models.base import BaseModel


class User(Base, BaseModel):
    """User model for authentication and profile management."""
    
    __tablename__ = "users"
    
    # Authentication
    email = Column(String(255), unique=True, nullable=False, index=True)
    phone = Column(String(20), unique=True, nullable=True, index=True)
    password_hash = Column(String(255), nullable=False)
    
    # Profile
    full_name = Column(String(255), nullable=False)
    avatar_url = Column(Text, nullable=True)
    bio = Column(Text, nullable=True)
    
    # Preferences
    language = Column(String(10), default='fr', nullable=False)
    timezone = Column(String(50), default='UTC', nullable=False)
    
    # Status
    status = Column(
        String(20), 
        default='active', 
        nullable=False, 
        index=True
    )
    __table_args__ = (
        CheckConstraint("status IN ('active', 'suspended', 'deleted')", name='check_user_status'),
    )
    
    # Verification
    email_verified = Column(Boolean, default=False, nullable=False)
    phone_verified = Column(Boolean, default=False, nullable=False)
    
    # Terms
    terms_accepted = Column(Boolean, default=False, nullable=False)
    terms_accepted_at = Column(DateTime(timezone=True), nullable=True)
    
    # Login tracking
    last_login_at = Column(DateTime(timezone=True), nullable=True)
    login_count = Column(Integer, default=0, nullable=False)
    
    # Relationships
    # roles = relationship("UserRole", back_populates="user", cascade="all, delete-orphan")
    # sessions = relationship("UserSession", back_populates="user", cascade="all, delete-orphan")
    # notifications = relationship("Notification", back_populates="user", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User {self.email} ({self.status})>"
    
    def is_active(self):
        """Check if user is active."""
        return self.status == 'active' and self.deleted_at is None
    
    def verify_email(self):
        """Mark email as verified."""
        self.email_verified = True
    
    def verify_phone(self):
        """Mark phone as verified."""
        self.phone_verified = True
    
    def accept_terms(self):
        """Mark terms as accepted."""
        from datetime import datetime
        self.terms_accepted = True
        self.terms_accepted_at = datetime.utcnow()
    
    def record_login(self):
        """Record a login event."""
        from datetime import datetime
        self.last_login_at = datetime.utcnow()
        self.login_count += 1
