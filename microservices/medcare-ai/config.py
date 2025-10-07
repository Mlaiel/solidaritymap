"""
MedCare-AI Configuration
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    APP_NAME: str = "MedCare-AI"
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api/medcare"
    DEBUG: bool = False
    
    # Database
    DATABASE_URL: str = "postgresql://ia2good:password@localhost:5432/ia2good"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # AI Models
    ML_MODELS_PATH: str = "ml_models"
    SYMPTOM_MODEL_PATH: str = "ml_models/symptom_classifier.pkl"
    SKIN_MODEL_PATH: str = "ml_models/skin_condition_model.h5"
    XRAY_MODEL_PATH: str = "ml_models/xray_analyzer.h5"
    
    # WebRTC / Video Call
    TWILIO_ACCOUNT_SID: Optional[str] = None
    TWILIO_API_KEY: Optional[str] = None
    TWILIO_API_SECRET: Optional[str] = None
    
    # File Storage
    UPLOAD_DIR: str = "uploads"
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
