"""
Database setup and migrations
"""

CREATE_TABLES_SQL = """
-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Patients table
CREATE TABLE IF NOT EXISTS medcare_patients (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID UNIQUE NOT NULL,
    birth_date DATE NOT NULL,
    gender VARCHAR(20),
    blood_type VARCHAR(10),
    height_cm INTEGER,
    weight_kg FLOAT,
    allergies TEXT[],
    chronic_conditions TEXT[],
    current_medications JSONB,
    emergency_contact JSONB,
    insurance_info JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Symptom Reports table
CREATE TABLE IF NOT EXISTS medcare_symptom_reports (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    patient_id UUID REFERENCES medcare_patients(id),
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
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    symptom_report_id UUID REFERENCES medcare_symptom_reports(id),
    condition_name VARCHAR(255) NOT NULL,
    confidence FLOAT CHECK (confidence BETWEEN 0 AND 1),
    icd10_code VARCHAR(20),
    urgency VARCHAR(20) CHECK (urgency IN ('emergency', 'urgent', 'routine', 'monitor')),
    recommendations TEXT,
    differential_diagnoses JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Consultations table
CREATE TABLE IF NOT EXISTS medcare_consultations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    patient_id UUID REFERENCES medcare_patients(id),
    doctor_id UUID NOT NULL,
    symptom_report_id UUID REFERENCES medcare_symptom_reports(id),
    type VARCHAR(20) CHECK (type IN ('video', 'chat', 'phone', 'in_person')),
    status VARCHAR(20) DEFAULT 'scheduled',
    scheduled_at TIMESTAMP,
    started_at TIMESTAMP,
    ended_at TIMESTAMP,
    duration_minutes INTEGER,
    notes TEXT,
    diagnosis TEXT,
    amount DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT NOW()
);

-- Prescriptions table
CREATE TABLE IF NOT EXISTS medcare_prescriptions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    consultation_id UUID REFERENCES medcare_consultations(id),
    patient_id UUID REFERENCES medcare_patients(id),
    doctor_id UUID NOT NULL,
    medications JSONB NOT NULL,
    instructions TEXT,
    valid_until DATE,
    qr_code TEXT,
    dispensed BOOLEAN DEFAULT false,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Indexes
CREATE INDEX IF NOT EXISTS idx_medcare_patients_user ON medcare_patients(user_id);
CREATE INDEX IF NOT EXISTS idx_medcare_symptoms_patient ON medcare_symptom_reports(patient_id);
CREATE INDEX IF NOT EXISTS idx_medcare_consultations_patient ON medcare_consultations(patient_id);
CREATE INDEX IF NOT EXISTS idx_medcare_consultations_doctor ON medcare_consultations(doctor_id);
CREATE INDEX IF NOT EXISTS idx_medcare_prescriptions_patient ON medcare_prescriptions(patient_id);
"""


def run_migrations():
    """Run database migrations"""
    import psycopg2
    from config import settings
    
    # Parse DATABASE_URL
    # In production: use proper connection handling
    print("Running MedCare database migrations...")
    print("SQL commands generated. Execute with your database client.")
    print(CREATE_TABLES_SQL)


if __name__ == "__main__":
    run_migrations()
