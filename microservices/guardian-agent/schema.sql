-- ====================================
-- GUARDIAN-AGENT DATABASE SCHEMA
-- Module: Accessibilité & Protection Sourds/Malentendants
-- ====================================

-- Enable extensions
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ====================================
-- TABLE: guardian_profiles
-- ====================================
CREATE TABLE IF NOT EXISTS guardian_profiles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
    hearing_level VARCHAR(20) NOT NULL CHECK (hearing_level IN ('deaf', 'hard_of_hearing', 'cochlear_implant')),
    preferred_communication VARCHAR(20)[] DEFAULT '{"visual", "text"}',
    haptic_feedback BOOLEAN DEFAULT true,
    visual_alerts BOOLEAN DEFAULT true,
    audio_alerts BOOLEAN DEFAULT false,
    auto_sos BOOLEAN DEFAULT true,
    sos_countdown INTEGER DEFAULT 10 CHECK (sos_countdown BETWEEN 5 AND 30),
    emergency_contacts JSONB DEFAULT '[]',
    medical_info TEXT,
    accessibility_needs TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- ====================================
-- TABLE: guardian_sos_alerts
-- ====================================
CREATE TABLE IF NOT EXISTS guardian_sos_alerts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    location GEOGRAPHY(POINT, 4326),
    address TEXT,
    trigger_type VARCHAR(20) NOT NULL CHECK (trigger_type IN ('manual', 'fall_detection', 'panic_button', 'auto')),
    status VARCHAR(20) DEFAULT 'triggered' CHECK (status IN ('triggered', 'countdown', 'dispatched', 'cancelled', 'resolved')),
    countdown_seconds INTEGER,
    dispatched_at TIMESTAMP,
    cancelled_at TIMESTAMP,
    resolved_at TIMESTAMP,
    response_time INTERVAL,
    contacts_notified JSONB DEFAULT '[]',
    created_at TIMESTAMP DEFAULT NOW()
);

-- ====================================
-- TABLE: guardian_hazard_detections
-- ====================================
CREATE TABLE IF NOT EXISTS guardian_hazard_detections (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    hazard_type VARCHAR(50) NOT NULL,
    confidence FLOAT NOT NULL CHECK (confidence BETWEEN 0 AND 1),
    location GEOGRAPHY(POINT, 4326),
    audio_sample_url TEXT,
    user_feedback VARCHAR(20) CHECK (user_feedback IN ('correct', 'false_positive', 'missed', 'too_sensitive')),
    feedback_comment TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- ====================================
-- TABLE: guardian_communication_log
-- ====================================
CREATE TABLE IF NOT EXISTS guardian_communication_log (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    type VARCHAR(20) NOT NULL CHECK (type IN ('speech_to_text', 'text_to_speech', 'translation')),
    input_text TEXT,
    output_text TEXT,
    language_from VARCHAR(10),
    language_to VARCHAR(10),
    duration_ms INTEGER,
    quality_score FLOAT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- ====================================
-- INDEXES
-- ====================================
CREATE INDEX idx_guardian_profiles_user ON guardian_profiles(user_id);
CREATE INDEX idx_guardian_sos_user ON guardian_sos_alerts(user_id);
CREATE INDEX idx_guardian_sos_status ON guardian_sos_alerts(status);
CREATE INDEX idx_guardian_hazards_user ON guardian_hazard_detections(user_id);
CREATE INDEX idx_guardian_hazards_type ON guardian_hazard_detections(hazard_type);
CREATE INDEX idx_guardian_comm_user ON guardian_communication_log(user_id);
