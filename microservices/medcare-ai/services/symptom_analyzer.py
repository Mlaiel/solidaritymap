"""
Symptom Analyzer Service
AI-powered symptom analysis and preliminary diagnosis
"""
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)


class SymptomAnalyzerService:
    """
    Service for analyzing patient symptoms and generating preliminary diagnosis
    
    Uses ML/NLP to:
    1. Parse and understand symptom descriptions
    2. Classify into medical conditions
    3. Calculate urgency level
    4. Generate follow-up questions
    5. Provide recommendations
    """
    
    def __init__(self, db_session=None):
        self.db = db_session
        # TODO: Load ML model
        # self.model = load_model('ml_models/symptom_classifier.pkl')
        
    def analyze_symptoms(self, symptoms: Dict) -> Dict:
        """
        Analyze symptoms and generate preliminary diagnosis
        
        Algorithm:
        1. Parse symptoms (NLP)
        2. Vectorize symptoms (TF-IDF)
        3. ML Classification (Random Forest or Neural Network)
        4. Generate top 3 probable conditions
        5. Calculate urgency (emergency/urgent/routine)
        6. Generate recommendations
        
        Args:
            symptoms: Dictionary of symptoms from patient
            
        Returns:
            Dictionary with:
            - top_conditions: List of probable conditions with confidence
            - urgency: emergency/urgent/routine/monitor
            - recommendations: List of suggested actions
            - follow_up_questions: List of clarifying questions
            - medical_disclaimer: Important disclaimer text
        """
        # TODO: Implement ML-based symptom analysis
        
        # Placeholder logic
        severity = symptoms.get("severity", 5)
        duration_hours = symptoms.get("duration_hours", 0)
        
        # Calculate urgency based on severity and duration
        urgency = self.calculate_urgency(symptoms)
        
        return {
            "top_conditions": [
                {"name": "Common Cold", "confidence": 0.45, "icd10": "J00"},
                {"name": "Influenza", "confidence": 0.30, "icd10": "J11"},
                {"name": "Allergic Rhinitis", "confidence": 0.25, "icd10": "J30.4"}
            ],
            "urgency": urgency,
            "recommendations": self._generate_recommendations(urgency),
            "follow_up_questions": self._get_follow_up_questions(symptoms),
            "medical_disclaimer": (
                "This is a preliminary AI analysis and should not replace "
                "professional medical advice. Always consult with a qualified "
                "healthcare professional for accurate diagnosis and treatment."
            )
        }
    
    def calculate_urgency(self, symptoms: Dict) -> str:
        """
        Calculate urgency level based on symptoms
        
        Factors considered:
        - Specific symptoms (chest pain = emergency)
        - Severity (>8/10 = urgent)
        - Duration (>72h = more urgent)
        - Age (elderly/children = higher urgency)
        - Pre-existing conditions
        
        Returns:
            'emergency' | 'urgent' | 'routine' | 'monitor'
        """
        # TODO: Implement sophisticated urgency calculation
        
        severity = symptoms.get("severity", 5)
        duration_hours = symptoms.get("duration_hours", 0)
        symptom_types = symptoms.get("symptoms", {})
        
        # Red flags for emergency
        emergency_symptoms = ["chest_pain", "difficulty_breathing", "severe_bleeding", 
                             "loss_of_consciousness", "severe_head_injury"]
        
        for symptom in emergency_symptoms:
            if symptom in str(symptom_types).lower():
                return "emergency"
        
        if severity >= 9:
            return "urgent"
        elif severity >= 7 or duration_hours > 72:
            return "urgent"
        elif severity >= 5:
            return "routine"
        else:
            return "monitor"
    
    def ask_follow_up_questions(self, symptoms: Dict) -> List[str]:
        """
        Generate targeted follow-up questions to refine diagnosis
        
        Questions are dynamically selected based on initial symptoms
        to gather more specific information.
        """
        return self._get_follow_up_questions(symptoms)
    
    def _get_follow_up_questions(self, symptoms: Dict) -> List[str]:
        """Internal method to get follow-up questions"""
        # TODO: Implement intelligent question generation based on symptoms
        return [
            "Have you had a fever in the last 24 hours?",
            "Are you experiencing any difficulty breathing?",
            "Do you have any known allergies?",
            "Are you currently taking any medications?"
        ]
    
    def _generate_recommendations(self, urgency: str) -> List[str]:
        """Generate recommendations based on urgency level"""
        recommendations = {
            "emergency": [
                "Seek emergency medical care immediately",
                "Call emergency services (911 or local equivalent)",
                "Do not drive yourself - ask someone or call ambulance"
            ],
            "urgent": [
                "Schedule a consultation with a doctor within 24 hours",
                "Monitor symptoms closely",
                "Avoid strenuous activities",
                "Stay hydrated"
            ],
            "routine": [
                "Schedule a regular check-up with your doctor",
                "Rest and monitor symptoms",
                "Maintain a healthy diet and hydration",
                "Over-the-counter medications may help with minor symptoms"
            ],
            "monitor": [
                "Continue monitoring symptoms",
                "Rest and maintain good health practices",
                "Consult a doctor if symptoms worsen or persist",
                "Document any changes in symptoms"
            ]
        }
        
        return recommendations.get(urgency, recommendations["monitor"])
