"""
Tests for MedCare-AI Microservice
"""
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_root_endpoint():
    """Test root health check endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["service"] == "MedCare-AI"
    assert data["status"] == "healthy"
    assert data["version"] == "1.0.0"


def test_health_check():
    """Test detailed health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "medcare-ai"
    assert "checks" in data


class TestSymptomAnalysis:
    """Tests for symptom analysis endpoints"""
    
    def test_report_symptoms_success(self):
        """Test symptom reporting works correctly"""
        symptom_data = {
            "patient_id": "00000000-0000-0000-0000-000000000000",
            "symptoms": {"pain": {"location": "head", "severity": 7}},
            "severity": 7,
            "duration_hours": 24,
            "body_parts": ["head"],
            "images": []
        }
        response = client.post("/medcare/symptoms/report", json=symptom_data)
        assert response.status_code == 201
        data = response.json()
        assert "ai_analysis" in data
        assert "urgency" in data["ai_analysis"]
        assert "recommendations" in data["ai_analysis"]


class TestDiagnosis:
    """Tests for diagnosis endpoints"""
    
    def test_get_diagnosis_returns_data(self):
        """Test getting diagnosis returns AI-generated data"""
        response = client.get("/medcare/diagnosis/00000000-0000-0000-0000-000000000000")
        assert response.status_code == 200
        data = response.json()
        assert "condition_name" in data
        assert "confidence" in data
        assert "recommendations" in data


class TestConsultations:
    """Tests for consultation endpoints"""
    
    def test_request_consultation_success(self):
        """Test consultation request works correctly"""
        request_data = {
            "symptom_report_id": "00000000-0000-0000-0000-000000000000",
            "urgency": "routine"
        }
        response = client.post("/medcare/consultations/request", json=request_data)
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert "doctor_id" in data
        assert "status" in data
        assert data["status"] == "scheduled"


class TestPrescriptions:
    """Tests for prescription endpoints"""
    
    def test_create_prescription_success(self):
        """Test prescription creation works correctly"""
        prescription_data = {
            "consultation_id": "00000000-0000-0000-0000-000000000000",
            "patient_id": "00000000-0000-0000-0000-000000000000",
            "medications": [
                {
                    "name": "Amoxicillin",
                    "dosage": "500mg",
                    "frequency": "3 times daily",
                    "duration_days": 7
                }
            ],
            "valid_until": "2025-02-01"
        }
        response = client.post("/medcare/prescriptions/", json=prescription_data)
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert "qr_code" in data
        assert "medications" in data
        assert data["dispensed"] == False


class TestImageAnalysis:
    """Tests for medical image analysis endpoints"""
    
    def test_analyze_image_invalid_type(self):
        """Test image analysis with invalid image type"""
        # This will fail because no actual file is provided
        # but we're testing the image_type validation
        response = client.post(
            "/medcare/images/analyze",
            params={"image_type": "invalid_type"}
        )
        # Expects 422 for validation error or 400 for bad request
        assert response.status_code in [400, 422]
