"""
Pydantic Models for API validation
"""
from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import date, datetime
from uuid import UUID
from enum import Enum


class GenderEnum(str, Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"


class UrgencyLevel(str, Enum):
    EMERGENCY = "emergency"
    URGENT = "urgent"
    ROUTINE = "routine"
    MONITOR = "monitor"


class ConsultationType(str, Enum):
    VIDEO = "video"
    CHAT = "chat"
    PHONE = "phone"
    IN_PERSON = "in_person"


# Patient Schemas
class PatientCreate(BaseModel):
    user_id: UUID
    birth_date: date
    gender: Optional[GenderEnum] = None
    blood_type: Optional[str] = None
    height_cm: Optional[int] = None
    weight_kg: Optional[float] = None
    allergies: List[str] = []
    chronic_conditions: List[str] = []
    current_medications: Dict[str, Any] = {}
    emergency_contact: Dict[str, Any] = {}
    insurance_info: Dict[str, Any] = {}


class PatientResponse(BaseModel):
    id: UUID
    user_id: UUID
    birth_date: date
    gender: Optional[str]
    blood_type: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True


# Symptom Report Schemas
class SymptomReportCreate(BaseModel):
    symptoms: Dict[str, Any]
    severity: int = Field(ge=1, le=10)
    duration_hours: Optional[int] = None
    body_parts: List[str] = []
    images: List[str] = []


class SymptomReportResponse(BaseModel):
    id: UUID
    patient_id: UUID
    symptoms: Dict[str, Any]
    severity: int
    duration_hours: Optional[int]
    body_parts: List[str]
    ai_analysis: Optional[Dict[str, Any]]
    created_at: datetime
    
    class Config:
        from_attributes = True


# Diagnosis Schemas
class DiagnosisCreate(BaseModel):
    symptom_report_id: UUID
    condition_name: str
    confidence: float = Field(ge=0.0, le=1.0)
    icd10_code: Optional[str] = None
    urgency: UrgencyLevel
    recommendations: Optional[str] = None
    differential_diagnoses: Dict[str, Any] = {}


class DiagnosisResponse(BaseModel):
    id: UUID
    symptom_report_id: UUID
    condition_name: str
    confidence: float
    urgency: str
    recommendations: Optional[str]
    differential_diagnoses: Dict[str, Any]
    created_at: datetime
    
    class Config:
        from_attributes = True


# Consultation Schemas
class ConsultationRequest(BaseModel):
    symptom_report_id: Optional[UUID] = None
    type: ConsultationType
    scheduled_at: Optional[datetime] = None
    notes: Optional[str] = None


class ConsultationResponse(BaseModel):
    id: UUID
    patient_id: UUID
    doctor_id: UUID
    type: str
    status: str
    scheduled_at: Optional[datetime]
    started_at: Optional[datetime]
    ended_at: Optional[datetime]
    created_at: datetime
    
    class Config:
        from_attributes = True


# Prescription Schemas
class MedicationItem(BaseModel):
    name: str
    dosage: str
    frequency: str
    duration: str
    instructions: Optional[str] = None


class PrescriptionCreate(BaseModel):
    consultation_id: Optional[UUID] = None
    patient_id: UUID
    medications: List[MedicationItem]
    instructions: Optional[str] = None
    valid_until: date


class PrescriptionResponse(BaseModel):
    id: UUID
    patient_id: UUID
    doctor_id: UUID
    medications: List[Dict[str, Any]]
    instructions: Optional[str]
    valid_until: date
    qr_code: Optional[str]
    dispensed: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


# Image Analysis Schemas
class ImageAnalysisRequest(BaseModel):
    image_type: str  # 'skin', 'xray', 'mri', etc.
    
    
class ImageAnalysisResponse(BaseModel):
    image_type: str
    predictions: List[Dict[str, Any]]
    confidence: float
    recommendations: str
