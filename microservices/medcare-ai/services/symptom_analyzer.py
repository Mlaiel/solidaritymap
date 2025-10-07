"""
Symptom Analyzer Service
AI-powered symptom analysis and diagnosis recommendation
"""
from typing import Dict, List, Any, Optional
import json
import re


class SymptomAnalyzerService:
    """Service for analyzing patient symptoms and providing diagnostic recommendations"""
    
    def __init__(self):
        self.urgency_keywords = {
            'emergency': ['chest pain', 'difficulty breathing', 'severe bleeding', 'unconscious', 
                         'stroke symptoms', 'heart attack', 'severe head injury', 'poisoning'],
            'urgent': ['high fever', 'severe pain', 'persistent vomiting', 'severe headache',
                      'sudden vision loss', 'severe allergic reaction', 'broken bone'],
            'routine': ['cold', 'flu', 'minor pain', 'rash', 'cough', 'sore throat'],
        }
        
        # Simple condition patterns (in production, use ML model)
        self.condition_patterns = {
            'appendicitis': {
                'symptoms': ['abdominal pain', 'nausea', 'fever', 'loss of appetite'],
                'confidence': 0.85,
                'urgency': 'emergency',
                'icd10': 'K35.80'
            },
            'flu': {
                'symptoms': ['fever', 'cough', 'fatigue', 'body aches', 'headache'],
                'confidence': 0.78,
                'urgency': 'routine',
                'icd10': 'J11.1'
            },
            'migraine': {
                'symptoms': ['severe headache', 'nausea', 'light sensitivity', 'visual disturbances'],
                'confidence': 0.82,
                'urgency': 'routine',
                'icd10': 'G43.909'
            },
            'pneumonia': {
                'symptoms': ['cough', 'fever', 'chest pain', 'difficulty breathing', 'fatigue'],
                'confidence': 0.80,
                'urgency': 'urgent',
                'icd10': 'J18.9'
            }
        }
    
    def analyze_symptoms(self, symptoms: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze symptoms and generate diagnostic recommendations
        
        Args:
            symptoms: Dictionary containing symptom information
            
        Returns:
            Analysis results with diagnosis, confidence, urgency
        """
        symptom_description = symptoms.get('description', '').lower()
        severity = symptoms.get('severity', 5)
        duration_hours = symptoms.get('duration_hours', 0)
        
        # Calculate urgency
        urgency = self.calculate_urgency(symptom_description, severity, duration_hours)
        
        # Find matching conditions
        matches = self._find_matching_conditions(symptom_description)
        
        if matches:
            best_match = matches[0]
            diagnosis = {
                'condition_name': best_match['name'],
                'confidence': best_match['confidence'],
                'icd10_code': best_match['icd10'],
                'urgency': urgency,
                'recommendations': self._generate_recommendations(best_match['name'], urgency),
                'differential_diagnoses': matches[1:3] if len(matches) > 1 else []
            }
        else:
            diagnosis = {
                'condition_name': 'Undetermined',
                'confidence': 0.0,
                'urgency': urgency,
                'recommendations': 'Please consult with a healthcare professional for proper diagnosis.',
                'differential_diagnoses': []
            }
        
        # Generate follow-up questions
        followup_questions = self.ask_followup_questions(symptoms)
        
        return {
            'diagnosis': diagnosis,
            'followup_questions': followup_questions,
            'analysis_timestamp': 'now',
            'requires_consultation': urgency in ['emergency', 'urgent']
        }
    
    def calculate_urgency(self, symptom_description: str, severity: int, duration_hours: int) -> str:
        """
        Calculate urgency level based on symptoms, severity, and duration
        
        Returns: 'emergency', 'urgent', 'routine', or 'monitor'
        """
        # Check for emergency keywords
        for keyword in self.urgency_keywords['emergency']:
            if keyword in symptom_description:
                return 'emergency'
        
        # Check for urgent keywords
        for keyword in self.urgency_keywords['urgent']:
            if keyword in symptom_description:
                return 'urgent'
        
        # Severity-based urgency
        if severity >= 8:
            return 'urgent'
        elif severity >= 6:
            return 'routine'
        
        # Duration-based urgency
        if duration_hours > 168:  # More than 7 days
            return 'urgent'
        elif duration_hours > 72:  # More than 3 days
            return 'routine'
        
        return 'monitor'
    
    def _find_matching_conditions(self, symptom_description: str) -> List[Dict[str, Any]]:
        """Find conditions that match the described symptoms"""
        matches = []
        
        for condition_name, condition_data in self.condition_patterns.items():
            match_count = 0
            for symptom in condition_data['symptoms']:
                if symptom in symptom_description:
                    match_count += 1
            
            if match_count > 0:
                match_ratio = match_count / len(condition_data['symptoms'])
                confidence = condition_data['confidence'] * match_ratio
                
                matches.append({
                    'name': condition_name,
                    'confidence': round(confidence, 2),
                    'icd10': condition_data['icd10'],
                    'urgency': condition_data['urgency'],
                    'matched_symptoms': match_count
                })
        
        # Sort by confidence
        matches.sort(key=lambda x: x['confidence'], reverse=True)
        return matches
    
    def ask_followup_questions(self, symptoms: Dict[str, Any]) -> List[str]:
        """Generate targeted follow-up questions to refine diagnosis"""
        questions = []
        symptom_description = symptoms.get('description', '').lower()
        
        if 'pain' in symptom_description:
            questions.extend([
                "On a scale of 1-10, how would you rate the pain intensity?",
                "Is the pain constant or does it come and go?",
                "What makes the pain better or worse?"
            ])
        
        if 'fever' in symptom_description:
            questions.extend([
                "Have you measured your temperature? What was it?",
                "How long have you had the fever?",
                "Are you experiencing chills or sweating?"
            ])
        
        if 'cough' in symptom_description:
            questions.extend([
                "Is your cough dry or producing mucus?",
                "What color is the mucus (if any)?",
                "Does coughing make your chest hurt?"
            ])
        
        return questions[:5]  # Limit to 5 questions
    
    def _generate_recommendations(self, condition: str, urgency: str) -> str:
        """Generate recommendations based on condition and urgency"""
        recommendations_map = {
            'appendicitis': "Seek immediate emergency care. Do not eat or drink anything. This condition may require surgery.",
            'flu': "Rest, stay hydrated, and consider over-the-counter medications for symptom relief. Seek medical attention if symptoms worsen.",
            'migraine': "Rest in a dark, quiet room. Over-the-counter pain relievers may help. Consider keeping a headache diary.",
            'pneumonia': "Seek medical attention soon. You may need antibiotics. Rest and stay hydrated."
        }
        
        base_recommendation = recommendations_map.get(condition, "Consult with a healthcare professional for proper diagnosis and treatment.")
        
        if urgency == 'emergency':
            return f"🚨 EMERGENCY: {base_recommendation} Call emergency services immediately."
        elif urgency == 'urgent':
            return f"⚠️ URGENT: {base_recommendation} Seek medical attention within 24 hours."
        else:
            return base_recommendation
