"""
Hazard Detection Model
"""
from datetime import datetime
from typing import Optional
from uuid import UUID
from enum import Enum
from pydantic import BaseModel, Field


class HazardType(str, Enum):
    """Types de dangers détectables"""
    VEHICLE_HORN = "vehicle_horn"
    SIREN = "siren"
    ALARM = "alarm"
    DOG_BARK = "dog_bark"
    BREAKING_GLASS = "breaking_glass"
    SCREAM = "scream"
    DOOR_KNOCK = "door_knock"
    PHONE_RING = "phone_ring"
    UNKNOWN = "unknown"


class UrgencyLevel(str, Enum):
    """Niveau d'urgence"""
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class UserFeedback(str, Enum):
    """Feedback utilisateur sur détection"""
    CORRECT = "correct"
    FALSE_POSITIVE = "false_positive"
    MISSED = "missed"
    TOO_SENSITIVE = "too_sensitive"


class HazardDetection(BaseModel):
    """Détection de danger"""
    id: Optional[UUID] = None
    user_id: Optional[UUID] = None
    hazard_type: HazardType
    confidence: float = Field(ge=0.0, le=1.0)
    location: Optional[dict] = None
    audio_sample_url: Optional[str] = None
    user_feedback: Optional[UserFeedback] = None
    feedback_comment: Optional[str] = None
    created_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class HazardDetectionResult(BaseModel):
    """Résultat d'analyse de danger"""
    hazard_detected: bool
    hazard_type: HazardType
    confidence: float
    urgency: UrgencyLevel
    alert_message: str


class HazardFeedbackRequest(BaseModel):
    """Feedback sur une détection"""
    feedback: UserFeedback
    comment: Optional[str] = None
