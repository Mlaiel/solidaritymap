-- MedCare-AI Database Schema
-- Telemedicine and AI Diagnostic System

-- Patients table
CREATE TABLE IF NOT EXISTS medcare_patients (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID UNIQUE NOT NULL,
    birth_date DATE NOT NULL,
    gender VARCHAR(20),
    blood_type VARCHAR(10),
    height_cm INTEGER,
    weight_kg FLOAT,
    allergies TEXT[],
    chronic_conditions TEXT[],
    current_medications JSONB DEFAULT '[]'::jsonb,
    emergency_contact JSONB,
    insurance_info JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Symptom reports table
CREATE TABLE IF NOT EXISTS medcare_symptom_reports (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id UUID NOT NULL REFERENCES medcare_patients(id) ON DELETE CASCADE,
    symptoms JSONB NOT NULL,
    severity INTEGER CHECK (severity BETWEEN 1 AND 10),
    duration_hours INTEGER,
    body_parts TEXT[],
    images TEXT[],
    ai_analysis JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Diagnoses table
CREATE TABLE IF NOT EXISTS medcare_diagnoses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    symptom_report_id UUID NOT NULL REFERENCES medcare_symptom_reports(id) ON DELETE CASCADE,
    condition_name VARCHAR(255) NOT NULL,
    confidence FLOAT CHECK (confidence BETWEEN 0 AND 1),
    icd10_code VARCHAR(20),
    urgency VARCHAR(20) CHECK (urgency IN ('emergency', 'urgent', 'routine', 'monitor')),
    recommendations TEXT,
    differential_diagnoses JSONB DEFAULT '[]'::jsonb,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Consultations table
CREATE TABLE IF NOT EXISTS medcare_consultations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id UUID NOT NULL REFERENCES medcare_patients(id) ON DELETE CASCADE,
    doctor_id UUID,
    symptom_report_id UUID REFERENCES medcare_symptom_reports(id),
    type VARCHAR(20) CHECK (type IN ('video', 'chat', 'phone', 'in_person')),
    status VARCHAR(20) DEFAULT 'scheduled' CHECK (status IN ('scheduled', 'in_progress', 'completed', 'cancelled', 'no_show')),
    scheduled_at TIMESTAMP,
    started_at TIMESTAMP,
    ended_at TIMESTAMP,
    duration_minutes INTEGER,
    notes TEXT,
    diagnosis TEXT,
    amount DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Prescriptions table
CREATE TABLE IF NOT EXISTS medcare_prescriptions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    consultation_id UUID NOT NULL REFERENCES medcare_consultations(id) ON DELETE CASCADE,
    patient_id UUID NOT NULL REFERENCES medcare_patients(id) ON DELETE CASCADE,
    doctor_id UUID NOT NULL,
    medications JSONB NOT NULL,
    instructions TEXT,
    valid_until DATE NOT NULL,
    qr_code TEXT NOT NULL UNIQUE,
    dispensed BOOLEAN DEFAULT false,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Medical images table
CREATE TABLE IF NOT EXISTS medcare_medical_images (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id UUID NOT NULL REFERENCES medcare_patients(id) ON DELETE CASCADE,
    symptom_report_id UUID REFERENCES medcare_symptom_reports(id),
    image_type VARCHAR(50) NOT NULL, -- skin, xray, mri, ct_scan, etc.
    image_url TEXT NOT NULL,
    ai_analysis JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Video call sessions table
CREATE TABLE IF NOT EXISTS medcare_video_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    consultation_id UUID NOT NULL REFERENCES medcare_consultations(id) ON DELETE CASCADE,
    room_id TEXT NOT NULL UNIQUE,
    provider VARCHAR(50), -- twilio, jitsi, custom
    session_data JSONB,
    started_at TIMESTAMP DEFAULT NOW(),
    ended_at TIMESTAMP,
    duration_minutes INTEGER
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_medcare_patients_user ON medcare_patients(user_id);
CREATE INDEX IF NOT EXISTS idx_medcare_symptoms_patient ON medcare_symptom_reports(patient_id);
CREATE INDEX IF NOT EXISTS idx_medcare_symptoms_created ON medcare_symptom_reports(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_medcare_diagnoses_symptom ON medcare_diagnoses(symptom_report_id);
CREATE INDEX IF NOT EXISTS idx_medcare_consultations_patient ON medcare_consultations(patient_id);
CREATE INDEX IF NOT EXISTS idx_medcare_consultations_doctor ON medcare_consultations(doctor_id);
CREATE INDEX IF NOT EXISTS idx_medcare_consultations_status ON medcare_consultations(status);
CREATE INDEX IF NOT EXISTS idx_medcare_consultations_scheduled ON medcare_consultations(scheduled_at);
CREATE INDEX IF NOT EXISTS idx_medcare_prescriptions_patient ON medcare_prescriptions(patient_id);
CREATE INDEX IF NOT EXISTS idx_medcare_prescriptions_qr ON medcare_prescriptions(qr_code);
CREATE INDEX IF NOT EXISTS idx_medcare_images_patient ON medcare_medical_images(patient_id);

-- Triggers for updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_medcare_patients_updated_at BEFORE UPDATE ON medcare_patients
FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_medcare_consultations_updated_at BEFORE UPDATE ON medcare_consultations
FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
