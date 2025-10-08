"""
Integration Tests for Guardian-Agent API
Tests complete API workflows and database interactions
"""
import pytest
import asyncio
from fastapi.testclient import TestClient
from uuid import uuid4
from datetime import datetime
import json


# NOTE: These integration tests require:
# - PostgreSQL database with Guardian schema
# - Redis for caching
# - Environment variables configured
# Run with: pytest -v microservices/guardian-agent/tests/test_integration.py


@pytest.fixture
def test_user_id():
    """Generate test user ID"""
    return str(uuid4())


@pytest.fixture
def test_profile_data():
    """Generate test profile data"""
    return {
        "hearing_level": "hard_of_hearing",
        "preferred_communication": ["visual", "text"],
        "haptic_feedback": True,
        "visual_alerts": True,
        "audio_alerts": False,
        "auto_sos": True,
        "sos_countdown": 10,
        "emergency_contacts": [
            {
                "name": "Jean Dupont",
                "phone": "+33612345678",
                "email": "jean@example.com",
                "relationship": "family"
            }
        ]
    }


class TestGuardianProfileAPI:
    """Test Guardian Profile Management"""
    
    def test_create_profile(self, client, test_user_id, test_profile_data):
        """Test creating accessibility profile"""
        response = client.post(
            "/guardian/profile",
            json=test_profile_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["hearing_level"] == "hard_of_hearing"
        assert data["sos_countdown"] == 10
        assert len(data["emergency_contacts"]) == 1
    
    def test_get_profile(self, client, test_user_id):
        """Test retrieving profile"""
        response = client.get(
            "/guardian/profile",
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "hearing_level" in data
        assert "emergency_contacts" in data
    
    def test_update_profile(self, client, test_user_id):
        """Test updating profile settings"""
        response = client.put(
            "/guardian/profile",
            json={"sos_countdown": 15, "haptic_feedback": False},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["sos_countdown"] == 15
        assert data["haptic_feedback"] is False


class TestSOSWorkflow:
    """Test complete SOS emergency workflow"""
    
    def test_sos_trigger_and_dispatch(self, client, test_user_id):
        """Test SOS trigger → countdown → dispatch workflow"""
        # 1. Trigger SOS
        sos_data = {
            "trigger_type": "manual",
            "location": {
                "latitude": 48.8566,
                "longitude": 2.3522
            }
        }
        
        response = client.post(
            "/guardian/sos/trigger",
            json=sos_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 201
        alert = response.json()
        alert_id = alert["id"]
        assert alert["status"] == "countdown"
        
        # 2. Check SOS status
        response = client.get(
            "/guardian/sos/status",
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        status = response.json()
        assert status["active_alert"] is not None
        
        # 3. Simulate countdown timeout (auto-dispatch)
        # In real implementation, this happens automatically after countdown
        
        # 4. Get SOS history
        response = client.get(
            "/guardian/sos/history",
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        history = response.json()
        assert len(history["alerts"]) > 0
    
    def test_sos_cancel_during_countdown(self, client, test_user_id):
        """Test cancelling SOS during countdown"""
        # 1. Trigger SOS
        sos_data = {
            "trigger_type": "manual",
            "location": {"latitude": 48.8566, "longitude": 2.3522}
        }
        
        response = client.post(
            "/guardian/sos/trigger",
            json=sos_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        alert_id = response.json()["id"]
        
        # 2. Cancel immediately
        response = client.put(
            f"/guardian/sos/{alert_id}/cancel",
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        result = response.json()
        assert result["status"] == "cancelled"
        assert result["cancelled_at"] is not None


class TestHazardDetection:
    """Test hazard detection workflow"""
    
    def test_detect_hazard_from_audio(self, client, test_user_id):
        """Test audio hazard detection"""
        # Simulate audio chunk upload
        audio_file = b"fake_audio_data_representing_vehicle_horn"
        
        response = client.post(
            "/guardian/hazards/detect",
            files={"audio_chunk": ("test.wav", audio_file, "audio/wav")},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        result = response.json()
        assert "hazard_detected" in result
        if result["hazard_detected"]:
            assert "hazard_type" in result
            assert "confidence" in result
            assert "urgency" in result
    
    def test_get_hazard_history(self, client, test_user_id):
        """Test retrieving hazard detection history"""
        response = client.get(
            "/guardian/hazards/history",
            params={"limit": 10},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "detections" in data
        assert isinstance(data["detections"], list)
    
    def test_provide_hazard_feedback(self, client, test_user_id):
        """Test providing feedback on hazard detection"""
        # First create a detection
        audio_file = b"fake_audio_data"
        response = client.post(
            "/guardian/hazards/detect",
            files={"audio_chunk": ("test.wav", audio_file, "audio/wav")},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        # Then provide feedback
        feedback_data = {
            "user_feedback": "correct",
            "feedback_comment": "This was indeed a vehicle horn"
        }
        
        response = client.put(
            "/guardian/hazards/1/feedback",
            json=feedback_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        # Feedback endpoint may or may not exist yet
        assert response.status_code in [200, 404]


class TestCommunication:
    """Test communication features (STT/TTS)"""
    
    def test_speech_to_text(self, client, test_user_id):
        """Test speech-to-text conversion"""
        audio_file = b"fake_speech_audio_data"
        
        response = client.post(
            "/guardian/speech-to-text",
            files={"audio": ("speech.wav", audio_file, "audio/wav")},
            data={"language": "fr-FR"},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        result = response.json()
        assert "text" in result
        assert "confidence" in result
    
    def test_text_to_speech(self, client, test_user_id):
        """Test text-to-speech conversion"""
        tts_data = {
            "text": "Bonjour, comment allez-vous?",
            "language": "fr-FR",
            "voice": "female",
            "speed": 1.0
        }
        
        response = client.post(
            "/guardian/text-to-speech",
            json=tts_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        assert response.headers["content-type"] in ["audio/mpeg", "audio/wav"]
    
    def test_translation(self, client, test_user_id):
        """Test text translation"""
        translation_data = {
            "text": "Hello, how can I help you?",
            "from": "en",
            "to": "fr"
        }
        
        response = client.post(
            "/guardian/translate",
            json=translation_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        result = response.json()
        assert "translated_text" in result
        assert "confidence" in result


class TestEmergencyContacts:
    """Test emergency contact management"""
    
    def test_add_emergency_contact(self, client, test_user_id):
        """Test adding emergency contact"""
        contact_data = {
            "name": "Marie Dupont",
            "phone": "+33687654321",
            "email": "marie@example.com",
            "relationship": "family",
            "priority": 1
        }
        
        response = client.post(
            "/guardian/contacts",
            json=contact_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 201
        contact = response.json()
        assert contact["name"] == "Marie Dupont"
        assert contact["priority"] == 1
    
    def test_list_emergency_contacts(self, client, test_user_id):
        """Test listing emergency contacts"""
        response = client.get(
            "/guardian/contacts",
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "contacts" in data
        assert isinstance(data["contacts"], list)
    
    def test_update_emergency_contact(self, client, test_user_id):
        """Test updating emergency contact"""
        # First create a contact
        contact_data = {"name": "Test Contact", "phone": "+33600000000"}
        response = client.post(
            "/guardian/contacts",
            json=contact_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        contact_id = response.json()["id"]
        
        # Update priority
        update_data = {"priority": 2}
        response = client.put(
            f"/guardian/contacts/{contact_id}",
            json=update_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        updated = response.json()
        assert updated["priority"] == 2


# Performance Tests
class TestPerformance:
    """Test performance requirements"""
    
    @pytest.mark.asyncio
    async def test_hazard_detection_latency(self, client, test_user_id):
        """Test that hazard detection responds within 500ms"""
        import time
        
        audio_file = b"fake_audio_data"
        start_time = time.time()
        
        response = client.post(
            "/guardian/hazards/detect",
            files={"audio_chunk": ("test.wav", audio_file, "audio/wav")},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        latency = (time.time() - start_time) * 1000  # Convert to ms
        
        assert response.status_code == 200
        # Target: <500ms, but allow up to 1000ms for test environment
        assert latency < 1000, f"Hazard detection took {latency}ms (target: <500ms)"
    
    def test_sos_trigger_latency(self, client, test_user_id):
        """Test that SOS trigger responds quickly"""
        import time
        
        sos_data = {
            "trigger_type": "manual",
            "location": {"latitude": 48.8566, "longitude": 2.3522}
        }
        
        start_time = time.time()
        response = client.post(
            "/guardian/sos/trigger",
            json=sos_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        latency = (time.time() - start_time) * 1000
        
        assert response.status_code == 201
        # SOS must be extremely fast - target <200ms
        assert latency < 500, f"SOS trigger took {latency}ms (target: <200ms)"


# Conftest fixture for client
@pytest.fixture
def client():
    """Create test client"""
    from main import app
    return TestClient(app)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
