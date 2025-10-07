"""
Symptom Analysis API Routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict, Any
from uuid import UUID
from models.schemas import SymptomReportCreate, SymptomReportResponse
from services.symptom_analyzer import SymptomAnalyzerService

router = APIRouter()
symptom_analyzer = SymptomAnalyzerService()


@router.post("/symptoms/analyze", response_model=Dict[str, Any])
async def analyze_symptoms(symptom_report: SymptomReportCreate):
    """
    Analyze patient symptoms and provide diagnostic recommendations
    
    - **symptoms**: Dictionary containing symptom information
    - **severity**: Pain/discomfort level (1-10)
    - **duration_hours**: How long symptoms have persisted
    - **body_parts**: Affected body parts
    """
    try:
        # Prepare symptoms for analysis
        symptoms_data = {
            'description': str(symptom_report.symptoms.get('description', '')),
            'severity': symptom_report.severity,
            'duration_hours': symptom_report.duration_hours or 0,
            'body_parts': symptom_report.body_parts
        }
        
        # Analyze symptoms
        analysis = symptom_analyzer.analyze_symptoms(symptoms_data)
        
        return {
            'status': 'success',
            'analysis': analysis,
            'message': 'Symptom analysis completed'
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Symptom analysis failed: {str(e)}"
        )


@router.post("/symptoms/urgency", response_model=Dict[str, Any])
async def calculate_urgency(
    symptom_description: str,
    severity: int,
    duration_hours: int = 0
):
    """
    Calculate urgency level for given symptoms
    
    Returns: emergency, urgent, routine, or monitor
    """
    try:
        urgency = symptom_analyzer.calculate_urgency(
            symptom_description.lower(),
            severity,
            duration_hours
        )
        
        return {
            'urgency': urgency,
            'description': _get_urgency_description(urgency)
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Urgency calculation failed: {str(e)}"
        )


@router.post("/symptoms/followup-questions", response_model=Dict[str, Any])
async def get_followup_questions(symptoms: Dict[str, Any]):
    """
    Get targeted follow-up questions to refine diagnosis
    """
    try:
        questions = symptom_analyzer.ask_followup_questions(symptoms)
        
        return {
            'questions': questions,
            'count': len(questions)
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate questions: {str(e)}"
        )


def _get_urgency_description(urgency: str) -> str:
    """Get human-readable urgency description"""
    descriptions = {
        'emergency': '🚨 Seek immediate emergency care',
        'urgent': '⚠️ Seek medical attention within 24 hours',
        'routine': 'Schedule appointment with healthcare provider',
        'monitor': 'Monitor symptoms and seek care if worsening'
    }
    return descriptions.get(urgency, 'Consult healthcare provider')
