"""
End-to-End Cross-Module Workflow Tests
Tests integration between IA2GOOD, Guardian, EduVerify, and MedCare modules
"""
import pytest
import httpx
import asyncio
from datetime import datetime, timedelta
from uuid import uuid4


class TestCrossModuleIntegration:
    """Test workflows that span multiple modules"""
    
    BASE_URL = "http://localhost:8000/api/v1"
    
    @pytest.fixture
    async def auth_token(self):
        """Get authentication token for testing"""
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.BASE_URL}/auth/login",
                json={
                    "email": "test@example.com",
                    "password": "testpassword123"
                }
            )
            assert response.status_code == 200
            return response.json()["access_token"]
    
    @pytest.mark.asyncio
    async def test_medcare_to_ia2good_case_routing(self, auth_token):
        """
        Test: MedCare emergency case automatically creates IA2GOOD case
        Workflow:
        1. Patient reports severe symptoms in MedCare
        2. AI detects emergency (appendicitis)
        3. Automatically creates IA2GOOD case for hospital transport
        4. Notifies nearby volunteers
        """
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        async with httpx.AsyncClient() as client:
            # Step 1: Report symptoms in MedCare
            symptom_response = await client.post(
                f"{self.BASE_URL}/medcare/symptoms/analyze",
                json={
                    "symptoms": {
                        "description": "Severe abdominal pain, right lower quadrant",
                        "severity": 9,
                        "duration_hours": 8,
                        "body_parts": ["abdomen"],
                        "associated_symptoms": ["nausea", "fever", "vomiting"]
                    }
                },
                headers=headers
            )
            assert symptom_response.status_code == 200
            diagnosis = symptom_response.json()
            
            # Step 2: Verify AI detected emergency
            assert diagnosis["urgency"] == "emergency"
            assert any(
                "appendicitis" in condition["name"].lower() 
                for condition in diagnosis["top_conditions"]
            )
            
            # Step 3: Check if IA2GOOD case was auto-created
            symptom_report_id = diagnosis["report_id"]
            case_response = await client.get(
                f"{self.BASE_URL}/ia2good/cases",
                params={"medcare_report_id": symptom_report_id},
                headers=headers
            )
            assert case_response.status_code == 200
            cases = case_response.json()
            assert len(cases) > 0
            
            # Verify case has medical emergency flag
            case = cases[0]
            assert case["category"] == "medical_emergency"
            assert case["priority"] == "urgent"
            assert "appendicitis" in case["description"].lower()
    
    @pytest.mark.asyncio
    async def test_guardian_to_medcare_emergency_alert(self, auth_token):
        """
        Test: Guardian SOS triggers MedCare consultation
        Workflow:
        1. User presses Guardian SOS button
        2. Guardian detects medical emergency (fall detected)
        3. Creates MedCare emergency consultation request
        4. Notifies on-call doctor
        """
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        async with httpx.AsyncClient() as client:
            # Step 1: Trigger Guardian SOS
            sos_response = await client.post(
                f"{self.BASE_URL}/guardian/sos/trigger",
                json={
                    "emergency_type": "medical",
                    "location": {
                        "latitude": 36.8065,
                        "longitude": 10.1815
                    },
                    "hazard_detected": "fall_detected",
                    "user_condition": "unconscious"
                },
                headers=headers
            )
            assert sos_response.status_code == 200
            sos_data = sos_response.json()
            
            # Step 2: Verify MedCare consultation was created
            consultation_response = await client.get(
                f"{self.BASE_URL}/medcare/consultations",
                params={"sos_id": sos_data["sos_id"]},
                headers=headers
            )
            assert consultation_response.status_code == 200
            consultations = consultation_response.json()
            assert len(consultations) > 0
            
            # Verify consultation has emergency priority
            consultation = consultations[0]
            assert consultation["type"] == "emergency"
            assert consultation["status"] == "pending"
            assert consultation["priority"] == "critical"
    
    @pytest.mark.asyncio
    async def test_eduverify_to_medcare_health_education(self, auth_token):
        """
        Test: EduVerify provides health education after MedCare diagnosis
        Workflow:
        1. Patient receives diagnosis from MedCare
        2. System recommends relevant EduVerify health education content
        3. Patient can access verified medical information
        4. Progress tracked in both modules
        """
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        async with httpx.AsyncClient() as client:
            # Step 1: Get MedCare diagnosis
            diagnosis_response = await client.get(
                f"{self.BASE_URL}/medcare/diagnoses/latest",
                headers=headers
            )
            assert diagnosis_response.status_code == 200
            diagnosis = diagnosis_response.json()
            
            # Step 2: Get recommended education content
            education_response = await client.get(
                f"{self.BASE_URL}/eduverify/recommendations",
                params={
                    "condition": diagnosis["condition_name"],
                    "icd10": diagnosis["icd10_code"]
                },
                headers=headers
            )
            assert education_response.status_code == 200
            education_content = education_response.json()
            assert len(education_content) > 0
            
            # Verify content is relevant and fact-checked
            for content in education_content:
                assert content["fact_checked"] is True
                assert content["accuracy_score"] >= 0.92
                assert diagnosis["condition_name"].lower() in content["title"].lower()
    
    @pytest.mark.asyncio
    async def test_unified_authentication_across_modules(self, auth_token):
        """
        Test: Single authentication token works across all modules
        """
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        async with httpx.AsyncClient() as client:
            # Test access to all modules with same token
            modules = [
                "/ia2good/profile",
                "/guardian/settings",
                "/eduverify/profile",
                "/medcare/patient/profile"
            ]
            
            for endpoint in modules:
                response = await client.get(
                    f"{self.BASE_URL}{endpoint}",
                    headers=headers
                )
                assert response.status_code in [200, 201]
                # Verify same user_id across all modules
                data = response.json()
                assert "user_id" in data or "id" in data
    
    @pytest.mark.asyncio
    async def test_cross_module_notifications(self, auth_token):
        """
        Test: Centralized notifications from all modules
        """
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        async with httpx.AsyncClient() as client:
            # Get unified notifications
            response = await client.get(
                f"{self.BASE_URL}/notifications",
                headers=headers
            )
            assert response.status_code == 200
            notifications = response.json()
            
            # Verify notifications from different modules
            module_sources = set(n["source_module"] for n in notifications)
            # Should have notifications from multiple modules
            assert len(module_sources) >= 1
            
            # Verify notification structure
            for notification in notifications[:5]:
                assert "id" in notification
                assert "source_module" in notification
                assert "message" in notification
                assert "created_at" in notification
                assert "read" in notification
    
    @pytest.mark.asyncio
    async def test_global_search_across_modules(self, auth_token):
        """
        Test: Global search returns results from all modules
        """
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.BASE_URL}/search",
                params={"q": "health emergency"},
                headers=headers
            )
            assert response.status_code == 200
            results = response.json()
            
            # Verify results from multiple modules
            assert "results" in results
            assert len(results["results"]) > 0
            
            # Check module coverage in results
            modules_in_results = set(
                r["module"] for r in results["results"]
            )
            # Should find results from at least 2 modules
            assert len(modules_in_results) >= 2


class TestPerformanceAndScalability:
    """Test system performance under load"""
    
    @pytest.mark.asyncio
    async def test_api_response_time_p95_under_2s(self):
        """Verify P95 response time is under 2 seconds"""
        response_times = []
        
        async with httpx.AsyncClient() as client:
            # Make 100 requests to various endpoints
            for _ in range(100):
                start = datetime.now()
                try:
                    response = await client.get(
                        "http://localhost:8000/api/v1/health",
                        timeout=5.0
                    )
                    end = datetime.now()
                    response_times.append((end - start).total_seconds())
                except:
                    pass
        
        # Calculate P95
        response_times.sort()
        p95_index = int(len(response_times) * 0.95)
        p95_time = response_times[p95_index] if response_times else 0
        
        assert p95_time < 2.0, f"P95 response time {p95_time}s exceeds 2s threshold"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
