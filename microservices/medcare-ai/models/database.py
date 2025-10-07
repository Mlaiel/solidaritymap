"""
Database Models for MedCare-AI
"""
from sqlalchemy import Column, String, Integer, Float, Date, DateTime, Text, Boolean, ARRAY, JSON, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
import uuid

Base = declarative_base()


class Patient(Base):
    """Patient profile with medical information"""
    __tablename__ = "medcare_patients"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), unique=True, nullable=False)
    birth_date = Column(Date, nullable=False)
    gender = Column(String(20))
    blood_type = Column(String(10))
    height_cm = Column(Integer)
    weight_kg = Column(Float)
    allergies = Column(ARRAY(Text))
    chronic_conditions = Column(ARRAY(Text))
    current_medications = Column(JSON)
    emergency_contact = Column(JSON)
    insurance_info = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class SymptomReport(Base):
    """Patient symptom reports for diagnosis"""
    __tablename__ = "medcare_symptom_reports"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("medcare_patients.id"), nullable=False)
    symptoms = Column(JSON, nullable=False)
    severity = Column(Integer, CheckConstraint('severity >= 1 AND severity <= 10'))
    duration_hours = Column(Integer)
    body_parts = Column(ARRAY(Text))
    images = Column(ARRAY(Text))
    ai_analysis = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Diagnosis(Base):
    """AI-generated diagnoses"""
    __tablename__ = "medcare_diagnoses"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symptom_report_id = Column(UUID(as_uuid=True), ForeignKey("medcare_symptom_reports.id"), nullable=False)
    condition_name = Column(String(255), nullable=False)
    confidence = Column(Float, CheckConstraint('confidence >= 0 AND confidence <= 1'))
    icd10_code = Column(String(20))
    urgency = Column(String(20), CheckConstraint("urgency IN ('emergency', 'urgent', 'routine', 'monitor')"))
    recommendations = Column(Text)
    differential_diagnoses = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Consultation(Base):
    """Telemedicine consultations"""
    __tablename__ = "medcare_consultations"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("medcare_patients.id"), nullable=False)
    doctor_id = Column(UUID(as_uuid=True), nullable=False)
    symptom_report_id = Column(UUID(as_uuid=True), ForeignKey("medcare_symptom_reports.id"))
    type = Column(String(20), CheckConstraint("type IN ('video', 'chat', 'phone', 'in_person')"))
    status = Column(String(20), default='scheduled')
    scheduled_at = Column(DateTime(timezone=True))
    started_at = Column(DateTime(timezone=True))
    ended_at = Column(DateTime(timezone=True))
    duration_minutes = Column(Integer)
    notes = Column(Text)
    diagnosis = Column(Text)
    amount = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Prescription(Base):
    """Electronic prescriptions"""
    __tablename__ = "medcare_prescriptions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    consultation_id = Column(UUID(as_uuid=True), ForeignKey("medcare_consultations.id"))
    patient_id = Column(UUID(as_uuid=True), ForeignKey("medcare_patients.id"), nullable=False)
    doctor_id = Column(UUID(as_uuid=True), nullable=False)
    medications = Column(JSON, nullable=False)
    instructions = Column(Text)
    valid_until = Column(Date)
    qr_code = Column(Text)
    dispensed = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
