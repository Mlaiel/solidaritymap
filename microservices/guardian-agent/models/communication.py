"""
Communication Models
"""
from datetime import datetime
from typing import Optional
from uuid import UUID
from enum import Enum
from pydantic import BaseModel


class CommunicationType(str, Enum):
    """Type de communication"""
    SPEECH_TO_TEXT = "speech_to_text"
    TEXT_TO_SPEECH = "text_to_speech"
    TRANSLATION = "translation"


class VoiceType(str, Enum):
    """Type de voix pour TTS"""
    MALE = "male"
    FEMALE = "female"
    NEUTRAL = "neutral"


class CommunicationLog(BaseModel):
    """Log de communication"""
    id: Optional[UUID] = None
    user_id: UUID
    type: CommunicationType
    input_text: Optional[str] = None
    output_text: Optional[str] = None
    language_from: Optional[str] = None
    language_to: Optional[str] = None
    duration_ms: Optional[int] = None
    quality_score: Optional[float] = None
    created_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class STTRequest(BaseModel):
    """Requête Speech-to-Text"""
    language: str = "fr-FR"


class STTResponse(BaseModel):
    """Réponse Speech-to-Text"""
    text: str
    confidence: float
    language: str
    duration_seconds: float
    timestamps: Optional[list] = None


class TTSRequest(BaseModel):
    """Requête Text-to-Speech"""
    text: str
    language: str = "fr-FR"
    voice: VoiceType = VoiceType.FEMALE
    speed: float = 1.0


class TranslationRequest(BaseModel):
    """Requête de traduction"""
    text: str
    from_language: str
    to_language: str


class TranslationResponse(BaseModel):
    """Réponse de traduction"""
    translated_text: str
    from_language: str
    to_language: str
    confidence: float
