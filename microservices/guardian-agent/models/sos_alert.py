"""
SOS Alert Model
"""
from datetime import datetime
from typing import Optional, List
from uuid import UUID
from enum import Enum
from pydantic import BaseModel, Field


class TriggerType(str, Enum):
    """Type de déclenchement SOS"""
    MANUAL = "manual"
    FALL_DETECTION = "fall_detection"
    PANIC_BUTTON = "panic_button"
    AUTO = "auto"


class SOSStatus(str, Enum):
    """État de l'alerte SOS"""
    TRIGGERED = "triggered"
    COUNTDOWN = "countdown"
    DISPATCHED = "dispatched"
    CANCELLED = "cancelled"
    RESOLVED = "resolved"


class GeoPoint(BaseModel):
    """Point géographique"""
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)


class SOSAlert(BaseModel):
    """Alerte SOS"""
    id: Optional[UUID] = None
    user_id: UUID
    location: Optional[GeoPoint] = None
    address: Optional[str] = None
    trigger_type: TriggerType
    status: SOSStatus = SOSStatus.TRIGGERED
    countdown_seconds: Optional[int] = None
    dispatched_at: Optional[datetime] = None
    cancelled_at: Optional[datetime] = None
    resolved_at: Optional[datetime] = None
    response_time: Optional[str] = None
    contacts_notified: List[dict] = []
    created_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class SOSTriggerRequest(BaseModel):
    """Requête de déclenchement SOS"""
    location: Optional[GeoPoint] = None
    trigger_type: TriggerType = TriggerType.MANUAL


class SOSCancelRequest(BaseModel):
    """Requête d'annulation SOS"""
    reason: Optional[str] = None
