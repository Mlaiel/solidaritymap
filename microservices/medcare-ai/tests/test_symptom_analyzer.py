"""
Tests for Symptom Analyzer Service
"""
import pytest
from services.symptom_analyzer import SymptomAnalyzerService


@pytest.fixture
def analyzer():
    """Create symptom analyzer instance"""
    return SymptomAnalyzerService()


def test_diagnose_appendicitis(analyzer):
    """Test detection of appendicitis symptoms"""
    symptoms = {
        'description': 'severe abdominal pain with nausea and fever',
        'severity': 8,
        'duration_hours': 24
    }
    
    result = analyzer.analyze_symptoms(symptoms)
    
    assert 'diagnosis' in result
    assert result['diagnosis']['urgency'] in ['emergency', 'urgent']
    assert result['requires_consultation'] is True


def test_diagnose_flu(analyzer):
    """Test detection of flu symptoms"""
    symptoms = {
        'description': 'fever, cough, fatigue, and body aches',
        'severity': 5,
        'duration_hours': 48
    }
    
    result = analyzer.analyze_symptoms(symptoms)
    
    assert 'diagnosis' in result
    diagnosis = result['diagnosis']
    assert 'flu' in diagnosis['condition_name'].lower() or diagnosis['confidence'] > 0


def test_urgency_emergency(analyzer):
    """Test emergency urgency detection for chest pain"""
    urgency = analyzer.calculate_urgency('severe chest pain', 9, 1)
    
    assert urgency == 'emergency'


def test_urgency_routine(analyzer):
    """Test routine urgency for minor symptoms"""
    urgency = analyzer.calculate_urgency('minor headache', 3, 2)
    
    assert urgency in ['routine', 'monitor']


def test_followup_questions_pain(analyzer):
    """Test follow-up questions for pain symptoms"""
    symptoms = {
        'description': 'pain in the lower back'
    }
    
    questions = analyzer.ask_followup_questions(symptoms)
    
    assert len(questions) > 0
    assert any('pain' in q.lower() for q in questions)


def test_followup_questions_fever(analyzer):
    """Test follow-up questions for fever"""
    symptoms = {
        'description': 'high fever since yesterday'
    }
    
    questions = analyzer.ask_followup_questions(symptoms)
    
    assert len(questions) > 0
    assert any('fever' in q.lower() or 'temperature' in q.lower() for q in questions)


def test_calculate_urgency_high_severity(analyzer):
    """Test urgency calculation for high severity"""
    urgency = analyzer.calculate_urgency('general pain', 9, 12)
    
    assert urgency == 'urgent'


def test_calculate_urgency_long_duration(analyzer):
    """Test urgency calculation for long duration"""
    urgency = analyzer.calculate_urgency('persistent cough', 5, 200)
    
    assert urgency in ['urgent', 'routine']
