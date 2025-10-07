"""
Guardian-Agent Models
Database models for Guardian module
"""
from datetime import datetime
from typing import Optional, List
from uuid import UUID
from enum import Enum
from pydantic import BaseModel, Field, validator


class HearingLevel(str, Enum):
    """Niveau d'audition"""
    DEAF = "deaf"
    HARD_OF_HEARING = "hard_of_hearing"
    COCHLEAR_IMPLANT = "cochlear_implant"


class CommunicationType(str, Enum):
    """Type de communication préféré"""
    VISUAL = "visual"
    TEXT = "text"
    AUDIO = "audio"
    SIGN_LANGUAGE = "sign_language"


class AccessibilityProfile(BaseModel):
    """Profil accessibilité utilisateur"""
    id: Optional[UUID] = None
    user_id: UUID
    hearing_level: HearingLevel
    preferred_communication: List[CommunicationType] = [CommunicationType.VISUAL, CommunicationType.TEXT]
    haptic_feedback: bool = True
    visual_alerts: bool = True
    audio_alerts: bool = False
    auto_sos: bool = True
    sos_countdown: int = Field(default=10, ge=5, le=30)
    emergency_contacts: List[dict] = []
    medical_info: Optional[str] = None
    accessibility_needs: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class EmergencyContact(BaseModel):
    """Contact d'urgence"""
    name: str
    phone: str
    relationship: str
    priority: int = Field(ge=1, le=5)
    notify_sms: bool = True
    notify_call: bool = False
