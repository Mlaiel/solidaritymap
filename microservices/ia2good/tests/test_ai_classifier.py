"""Tests for AI classifier service"""
import pytest
from uuid import uuid4

from microservices.ia2good.services.ai_classifier import AIClassifierService


class MockCase:
    """Mock Case object for testing"""
    def __init__(self, title, description, case_type='other', urgency=5):
        self.id = uuid4()
        self.title = title
        self.description = description
        self.type = case_type
        self.urgency_level = urgency


class TestAIClassifierService:
    """Test suite for AIClassifierService"""
    
    def test_detect_urgency_critical(self):
        """Test urgency detection with critical keywords"""
        service = AIClassifierService()
        
        text = "Emergency! Person is dying and needs immediate help!"
        urgency = service.detect_urgency(text)
        
        assert urgency >= 8, f"Expected high urgency, got {urgency}"
    
    def test_detect_urgency_medium(self):
        """Test urgency detection with medium urgency"""
        service = AIClassifierService()
        
        text = "Person needs help with finding shelter"
        urgency = service.detect_urgency(text)
        
        assert 4 <= urgency <= 7, f"Expected medium urgency, got {urgency}"
    
    def test_detect_urgency_low(self):
        """Test urgency detection with low urgency"""
        service = AIClassifierService()
        
        text = "Looking for volunteers to organize a community event next month"
        urgency = service.detect_urgency(text)
        
        # Base score is 5, but we accept anything <= 7 as low-medium
        assert urgency <= 7, f"Expected low-medium urgency, got {urgency}"
    
    def test_detect_type_homeless(self):
        """Test detecting homeless case type"""
        service = AIClassifierService()
        
        text = "homeless person needs shelter in the cold"
        case_type = service._detect_type(text)
        
        assert case_type == 'homeless'
    
    def test_detect_type_animal(self):
        """Test detecting animal case type"""
        service = AIClassifierService()
        
        text = "stray dog injured needs veterinary care"
        case_type = service._detect_type(text)
        
        assert case_type == 'animal'
    
    def test_detect_type_emergency(self):
        """Test detecting emergency case type"""
        service = AIClassifierService()
        
        text = "emergency accident on the highway"
        case_type = service._detect_type(text)
        
        assert case_type == 'emergency'
    
    def test_detect_skills_medical(self):
        """Test detecting medical skills requirement"""
        service = AIClassifierService()
        
        text = "person is injured and bleeding needs medical attention"
        skills = service._detect_skills(text)
        
        assert 'medical' in skills
    
    def test_detect_skills_shelter(self):
        """Test detecting shelter skills requirement"""
        service = AIClassifierService()
        
        text = "homeless person needs housing and accommodation"
        skills = service._detect_skills(text)
        
        assert 'shelter' in skills
    
    def test_detect_skills_food(self):
        """Test detecting food skills requirement"""
        service = AIClassifierService()
        
        text = "person is hungry and needs food urgently"
        skills = service._detect_skills(text)
        
        assert 'food' in skills
    
    def test_detect_skills_multiple(self):
        """Test detecting multiple skills"""
        service = AIClassifierService()
        
        text = "injured homeless person needs medical care, food, and shelter"
        skills = service._detect_skills(text)
        
        assert 'medical' in skills
        assert 'food' in skills
        assert 'shelter' in skills
    
    def test_classify_case_homeless(self):
        """Test full case classification for homeless case"""
        service = AIClassifierService()
        
        case = MockCase(
            title="Homeless person in need",
            description="Elderly man sleeping on the street, needs shelter and food urgently",
            case_type='homeless',
            urgency=8
        )
        
        classification = service.classify_case(case)
        
        assert classification is not None
        assert 'type' in classification
        assert 'urgency_detected' in classification
        assert 'skills_needed' in classification
        assert 'confidence' in classification
        
        assert classification['type'] == 'homeless'
        assert classification['urgency_detected'] >= 5
        assert 'shelter' in classification['skills_needed'] or 'food' in classification['skills_needed']
    
    def test_classify_case_emergency(self):
        """Test full case classification for emergency"""
        service = AIClassifierService()
        
        case = MockCase(
            title="Emergency accident",
            description="Car accident on highway, person injured and bleeding",
            case_type='emergency',
            urgency=9
        )
        
        classification = service.classify_case(case)
        
        assert classification['type'] == 'emergency'
        assert classification['urgency_detected'] >= 7
        assert 'medical' in classification['skills_needed']
    
    def test_classify_case_animal(self):
        """Test full case classification for animal case"""
        service = AIClassifierService()
        
        case = MockCase(
            title="Injured stray dog",
            description="Found a stray dog with injured leg, needs veterinary care",
            case_type='animal',
            urgency=6
        )
        
        classification = service.classify_case(case)
        
        assert classification['type'] == 'animal'
        assert 'animal' in classification['skills_needed']
    
    def test_extract_keywords(self):
        """Test keyword extraction"""
        service = AIClassifierService()
        
        text = "urgent help needed for homeless person with medical emergency"
        keywords = service._extract_keywords(text)
        
        assert len(keywords) > 0
        assert isinstance(keywords, list)
        # Should filter out stop words
        assert 'the' not in keywords
        assert 'a' not in keywords
    
    def test_get_recommended_actions_high_urgency(self):
        """Test recommended actions for high urgency"""
        service = AIClassifierService()
        
        actions = service._get_recommended_actions('emergency', urgency=9)
        
        assert len(actions) > 0
        assert any('emergency' in action.lower() for action in actions)
    
    def test_get_recommended_actions_homeless(self):
        """Test recommended actions for homeless case"""
        service = AIClassifierService()
        
        actions = service._get_recommended_actions('homeless', urgency=6)
        
        assert len(actions) > 0
        assert any('shelter' in action.lower() for action in actions)
    
    def test_urgency_with_exclamations(self):
        """Test that exclamation marks increase urgency"""
        service = AIClassifierService()
        
        text1 = "help needed"
        text2 = "help needed!!!"
        
        urgency1 = service.detect_urgency(text1)
        urgency2 = service.detect_urgency(text2)
        
        assert urgency2 > urgency1


class TestAIClassifierEdgeCases:
    """Test edge cases and error handling"""
    
    def test_empty_text(self):
        """Test with empty text"""
        service = AIClassifierService()
        
        text = ""
        urgency = service.detect_urgency(text)
        
        # Should return default/low urgency
        assert 1 <= urgency <= 10
    
    def test_no_skills_detected(self):
        """Test when no specific skills are detected"""
        service = AIClassifierService()
        
        text = "random text with no specific keywords"
        skills = service._detect_skills(text)
        
        # Should return general as fallback
        assert 'general' in skills
    
    def test_mixed_language(self):
        """Test with mixed language text"""
        service = AIClassifierService()
        
        text = "personne homeless needs aide urgente"
        case_type = service._detect_type(text)
        
        # Should still detect homeless
        assert case_type == 'homeless'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
