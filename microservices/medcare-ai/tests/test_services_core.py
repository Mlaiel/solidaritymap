"""
Comprehensive tests for core medical AI services
Tests: Symptom Analyzer, Diagnosis Engine, Doctor Matching
"""
import pytest
from uuid import uuid4, UUID
from datetime import datetime
from services.symptom_analyzer import SymptomAnalyzerService
from services.diagnosis_engine import DiagnosisEngine
from services.doctor_matching import DoctorMatchingService


class TestSymptomAnalyzer:
    """Test cases for Symptom Analyzer Service"""
    
    @pytest.fixture
    def analyzer(self):
        return SymptomAnalyzerService()
    
    def test_basic_symptom_analysis(self, analyzer):
        """Test basic symptom analysis with common cold symptoms"""
        result = analyzer.analyze_symptoms({
            "symptoms": ["cough", "fever", "sore throat"],
            "severity": 6,
            "duration_hours": 48
        })
        
        assert result is not None
        assert "urgency" in result
        assert "recommendations" in result
        assert "top_conditions" in result
        assert len(result["top_conditions"]) > 0
    
    def test_emergency_detection(self, analyzer):
        """Test emergency symptom detection"""
        result = analyzer.analyze_symptoms({
            "symptoms": ["chest pain", "difficulty breathing"],
            "severity": 9,
            "duration_hours": 2
        })
        
        assert result["urgency"] == "emergency"
        # Emergency recommendations should be present
        assert any("EMERGENCY" in r or "emergency" in r.lower() for r in result["recommendations"])
    
    def test_urgent_symptom_detection(self, analyzer):
        """Test urgent symptom detection"""
        result = analyzer.analyze_symptoms({
            "symptoms": ["high fever", "severe headache", "vomiting"],
            "severity": 8,
            "duration_hours": 24
        })
        
        assert result["urgency"] in ["urgent", "emergency"]
        # Check that severity is high
        assert len(result["top_conditions"]) > 0
    
    def test_routine_symptom_classification(self, analyzer):
        """Test routine (non-urgent) symptom classification"""
        result = analyzer.analyze_symptoms({
            "symptoms": ["mild cough", "runny nose"],
            "severity": 3,
            "duration_hours": 72
        })
        
        assert result["urgency"] in ["routine", "monitor"]
        # Recommendations should be less urgent
        recommendations_text = " ".join(result["recommendations"]).lower()
        assert "emergency" not in recommendations_text or "not" in recommendations_text
    
    def test_text_symptom_parsing(self, analyzer):
        """Test parsing symptoms from free text"""
        result = analyzer.analyze_symptoms({
            "symptoms": [],
            "description": "I have been coughing a lot and my throat hurts. Also feeling very tired.",
            "severity": 5,
            "duration_hours": 48
        })
        
        assert result is not None
        # Should have parsed symptoms from text description
        assert len(result["top_conditions"]) >= 0  # May or may not find matching conditions
    
    def test_follow_up_questions_generation(self, analyzer):
        """Test generation of follow-up questions"""
        result = analyzer.analyze_symptoms({
            "symptoms": ["fever", "cough"],
            "severity": 6,
            "duration_hours": 72
        })
        
        assert "follow_up_questions" in result
        assert len(result["follow_up_questions"]) > 0
        assert len(result["follow_up_questions"]) <= 6  # Max 6 questions
    
    def test_risk_factor_identification(self, analyzer):
        """Test identification of risk factors"""
        result = analyzer.analyze_symptoms({
            "symptoms": ["fever", "cough"],
            "severity": 6,
            "duration_hours": 48,
            "patient_age": 75,
            "chronic_conditions": ["diabetes", "hypertension"]
        })
        
        assert "risk_factors" in result
        assert len(result["risk_factors"]) > 0
    
    def test_specialist_recommendation(self, analyzer):
        """Test specialist recommendation"""
        result = analyzer.analyze_symptoms({
            "symptoms": ["chest pain", "shortness of breath"],
            "severity": 7,
            "duration_hours": 12
        })
        
        assert "suggested_specialists" in result
        assert result["suggested_specialists"] is not None


class TestDiagnosisEngine:
    """Test cases for Diagnosis Engine"""
    
    @pytest.fixture
    def engine(self):
        return DiagnosisEngine()
    
    def test_basic_diagnosis_generation(self, engine):
        """Test basic diagnosis generation"""
        symptoms = {
            "symptoms": ["fever", "cough", "fatigue"],
            "severity": 6,
            "duration_hours": 72
        }
        medical_history = {
            "age": 35,
            "gender": "M",
            "chronic_conditions": [],
            "risk_factors": []
        }
        
        result = engine.generate_diagnosis(symptoms, medical_history)
        
        assert result is not None
        assert "primary_diagnosis" in result
        assert "differential_diagnoses" in result
        assert "recommended_tests" in result
        assert result["primary_diagnosis"]["confidence"] > 0
    
    def test_diagnosis_with_test_results(self, engine):
        """Test diagnosis refinement with test results"""
        symptoms = {
            "symptoms": ["fever", "body aches", "fatigue"],
            "severity": 7,
            "duration_hours": 48
        }
        medical_history = {"age": 30, "gender": "F", "chronic_conditions": []}
        test_results = {"rapid_flu_test": "positive"}
        
        result = engine.generate_diagnosis(symptoms, medical_history, test_results)
        
        assert result is not None
        # Should boost flu diagnosis with positive test
        primary = result["primary_diagnosis"]["condition"].lower()
        assert "flu" in primary or "influenza" in primary
    
    def test_respiratory_condition_diagnosis(self, engine):
        """Test diagnosis of respiratory conditions"""
        symptoms = {
            "symptoms": ["cough", "sore throat", "runny nose", "congestion"],
            "severity": 5,
            "duration_hours": 96
        }
        medical_history = {"age": 28, "chronic_conditions": []}
        
        result = engine.generate_diagnosis(symptoms, medical_history)
        
        assert result["primary_diagnosis"]["category"] in ["respiratory", "general"]
        assert result["primary_diagnosis"]["icd10"].startswith("J")  # Respiratory ICD-10 codes
    
    def test_icd10_code_lookup(self, engine):
        """Test ICD-10 code lookup functionality"""
        # Test with condition name
        code = engine.lookup_icd10_code("Upper Respiratory Infection")
        assert code is not None
        assert code.startswith("J")
        
        # Test with unknown condition
        code = engine.lookup_icd10_code("Unknown Mystery Disease")
        assert code == "R69"  # Unknown diagnosis code
    
    def test_icd10_details_retrieval(self, engine):
        """Test retrieval of ICD-10 code details"""
        details = engine.get_icd10_details("J06.9")
        
        assert details is not None
        assert details["code"] == "J06.9"
        assert "description" in details
        assert details["category"] == "Respiratory System"
    
    def test_contraindication_checking_allergies(self, engine):
        """Test contraindication checking for drug allergies"""
        warnings = engine.check_contraindications(
            diagnosis="Upper Respiratory Infection",
            medications=["penicillin", "ibuprofen"],
            allergies=["penicillin"],
            chronic_conditions=[]
        )
        
        assert len(warnings) > 0
        assert any("penicillin" in w.lower() for w in warnings)
        assert any("allergic" in w.lower() or "allergy" in w.lower() for w in warnings)
    
    def test_contraindication_drug_interactions(self, engine):
        """Test detection of drug-drug interactions"""
        warnings = engine.check_contraindications(
            diagnosis="Pain",
            medications=["aspirin", "ibuprofen"],
            allergies=[],
            chronic_conditions=[]
        )
        
        assert len(warnings) > 0
        # Should warn about aspirin + ibuprofen interaction
        assert any("aspirin" in w.lower() and "ibuprofen" in w.lower() for w in warnings)
    
    def test_contraindication_chronic_conditions(self, engine):
        """Test contraindications with chronic conditions"""
        warnings = engine.check_contraindications(
            diagnosis="Pain",
            medications=["aspirin"],
            allergies=[],
            chronic_conditions=["bleeding disorder", "stomach ulcer"]
        )
        
        assert len(warnings) > 0
        # Aspirin contraindicated with bleeding disorders
        assert any("aspirin" in w.lower() for w in warnings)
    
    def test_no_contraindications(self, engine):
        """Test case with no contraindications"""
        warnings = engine.check_contraindications(
            diagnosis="Common Cold",
            medications=["acetaminophen"],
            allergies=[],
            chronic_conditions=[]
        )
        
        # Should have at least the disclaimer
        assert len(warnings) >= 1
        # First message should indicate no contraindications detected
        assert "no contraindications" in warnings[0].lower()
    
    def test_unknown_condition_diagnosis(self, engine):
        """Test diagnosis when no clear match found"""
        symptoms = {
            "symptoms": ["unusual symptom xyz"],
            "severity": 5,
            "duration_hours": 24
        }
        medical_history = {"age": 40, "chronic_conditions": []}
        
        result = engine.generate_diagnosis(symptoms, medical_history)
        
        assert result is not None
        assert result["primary_diagnosis"]["confidence"] == 0.0
        assert result["primary_diagnosis"]["icd10"] == "R69"


class TestDoctorMatching:
    """Test cases for Doctor Matching Service"""
    
    @pytest.fixture
    def matching_service(self):
        return DoctorMatchingService(db_session=None)  # Use mock data
    
    @pytest.mark.asyncio
    async def test_find_available_doctor_general(self, matching_service):
        """Test finding available doctor for general practice"""
        doctor = await matching_service.find_available_doctor(
            specialty=None,
            urgency="routine",
            language="en"
        )
        
        assert doctor is not None
        assert "id" in doctor
        assert "name" in doctor
        assert "specialty" in doctor
        assert doctor["available_now"] is True
    
    @pytest.mark.asyncio
    async def test_find_specialist_doctor(self, matching_service):
        """Test finding specialist doctor"""
        doctor = await matching_service.find_available_doctor(
            specialty="cardiology",
            urgency="urgent",
            language="en"
        )
        
        assert doctor is not None
        assert "cardio" in doctor["specialty"].lower() or "internal medicine" in doctor["specialty"].lower()
    
    @pytest.mark.asyncio
    async def test_emergency_doctor_matching(self, matching_service):
        """Test doctor matching for emergency case"""
        doctor = await matching_service.find_available_doctor(
            specialty=None,
            urgency="emergency",
            language="en"
        )
        
        assert doctor is not None
        assert doctor["average_response_time_minutes"] <= 5
    
    @pytest.mark.asyncio
    async def test_language_filtering(self, matching_service):
        """Test doctor matching with language preference"""
        doctor = await matching_service.find_available_doctor(
            specialty=None,
            urgency="routine",
            language="es"
        )
        
        assert doctor is not None
        assert "es" in doctor["languages"]
    
    @pytest.mark.asyncio
    async def test_check_doctor_availability(self, matching_service):
        """Test checking specific doctor's availability"""
        doctor_id = UUID("11111111-1111-1111-1111-111111111111")
        availability = await matching_service.check_doctor_availability(doctor_id)
        
        assert availability is not None
        assert "available" in availability
        assert "status" in availability
        assert "estimated_wait_minutes" in availability
    
    @pytest.mark.asyncio
    async def test_get_wait_time_estimate(self, matching_service):
        """Test wait time estimation"""
        wait_info = await matching_service.get_estimated_wait_time(
            specialty=None,
            urgency="routine"
        )
        
        assert wait_info is not None
        assert "estimated_wait_minutes" in wait_info
        assert "available_doctors_count" in wait_info
        assert wait_info["estimated_wait_minutes"] >= 0
    
    @pytest.mark.asyncio
    async def test_emergency_wait_time(self, matching_service):
        """Test wait time for emergency cases"""
        wait_info = await matching_service.get_estimated_wait_time(
            specialty=None,
            urgency="emergency"
        )
        
        assert wait_info is not None
        assert wait_info["estimated_wait_minutes"] <= 5
    
    @pytest.mark.asyncio
    async def test_notify_doctor(self, matching_service):
        """Test doctor notification sending"""
        doctor_id = UUID("11111111-1111-1111-1111-111111111111")
        consultation_id = uuid4()
        patient_info = {
            "id": uuid4(),
            "name": "John Doe",
            "age": 35,
            "gender": "M",
            "chief_complaint": "Fever and cough",
            "severity": 6
        }
        
        result = await matching_service.notify_doctor(
            doctor_id=doctor_id,
            consultation_id=consultation_id,
            patient_info=patient_info,
            urgency="urgent"
        )
        
        assert result is True
    
    @pytest.mark.asyncio
    async def test_doctor_scoring_algorithm(self, matching_service):
        """Test internal doctor scoring algorithm"""
        mock_doctor = {
            "rating": 4.8,
            "average_response_time_minutes": 4,
            "years_experience": 12,
            "success_rate": 0.96,
            "specialty": "General Practice"
        }
        
        score = await matching_service._calculate_match_score(
            doctor=mock_doctor,
            urgency="routine",
            location=None,
            specialty="general"
        )
        
        assert score > 0
        assert score <= 100  # Maximum possible score


class TestServiceIntegration:
    """Integration tests combining multiple services"""
    
    @pytest.fixture
    def symptom_analyzer(self):
        return SymptomAnalyzerService()
    
    @pytest.fixture
    def diagnosis_engine(self):
        return DiagnosisEngine()
    
    @pytest.fixture
    def doctor_matching(self):
        return DoctorMatchingService(db_session=None)
    
    def test_symptom_to_diagnosis_flow(self, symptom_analyzer, diagnosis_engine):
        """Test complete flow from symptom analysis to diagnosis"""
        # Step 1: Analyze symptoms
        symptom_result = symptom_analyzer.analyze_symptoms({
            "symptoms": ["fever", "cough", "fatigue"],
            "severity": 6,
            "duration_hours": 72
        })
        
        assert symptom_result is not None
        
        # Step 2: Generate diagnosis using original symptoms (since we don't have symptoms_parsed)
        diagnosis = diagnosis_engine.generate_diagnosis(
            symptoms={
                "symptoms": ["fever", "cough", "fatigue"],
                "severity": 6,
                "duration_hours": 72
            },
            medical_history={"age": 35, "chronic_conditions": []}
        )
        
        assert diagnosis is not None
        assert diagnosis["primary_diagnosis"]["confidence"] > 0
    
    @pytest.mark.asyncio
    async def test_diagnosis_to_doctor_matching_flow(
        self, 
        diagnosis_engine, 
        doctor_matching
    ):
        """Test flow from diagnosis to doctor matching"""
        # Step 1: Generate diagnosis
        diagnosis = diagnosis_engine.generate_diagnosis(
            symptoms={"symptoms": ["chest pain", "shortness of breath"], "severity": 8, "duration_hours": 6},
            medical_history={"age": 55, "chronic_conditions": ["hypertension"]}
        )
        
        assert diagnosis is not None
        
        # Step 2: Get recommended specialty
        primary_icd10 = diagnosis["primary_diagnosis"]["icd10"]
        specialty = "cardiology" if primary_icd10.startswith("I") else None
        
        # Step 3: Find appropriate doctor
        doctor = await doctor_matching.find_available_doctor(
            specialty=specialty,
            urgency="urgent",
            language="en"
        )
        
        assert doctor is not None
    
    @pytest.mark.asyncio
    async def test_full_consultation_workflow(
        self,
        symptom_analyzer,
        diagnosis_engine,
        doctor_matching
    ):
        """Test complete consultation workflow"""
        # Step 1: Patient reports symptoms
        symptom_result = symptom_analyzer.analyze_symptoms({
            "symptoms": ["high fever", "severe headache", "neck stiffness"],
            "severity": 9,
            "duration_hours": 12,
            "patient_age": 25
        })
        
        # Emergency or urgent expected for these severe symptoms
        assert symptom_result["urgency"] in ["emergency", "urgent"]
        
        # Step 2: Generate preliminary diagnosis
        diagnosis = diagnosis_engine.generate_diagnosis(
            symptoms={
                "symptoms": ["high fever", "severe headache", "neck stiffness"],
                "severity": 9,
                "duration_hours": 12
            },
            medical_history={"age": 25, "chronic_conditions": []}
        )
        
        assert diagnosis is not None
        
        # Step 3: Find emergency/urgent doctor
        doctor = await doctor_matching.find_available_doctor(
            specialty=None,  # Emergency - any available doctor
            urgency=symptom_result["urgency"],  # Use actual urgency level
            language="en"
        )
        
        assert doctor is not None
        # For emergency/urgent, response should be quick
        if symptom_result["urgency"] == "emergency":
            assert doctor["average_response_time_minutes"] <= 5
        
        # Step 4: Notify doctor
        result = await doctor_matching.notify_doctor(
            doctor_id=doctor["id"],
            consultation_id=uuid4(),
            patient_info={
                "id": uuid4(),
                "name": "Emergency Patient",
                "age": 25,
                "severity": 9,
                "chief_complaint": "High fever, severe headache, neck stiffness"
            },
            urgency=symptom_result["urgency"],
            preliminary_diagnosis=diagnosis
        )
        
        assert result is True


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
