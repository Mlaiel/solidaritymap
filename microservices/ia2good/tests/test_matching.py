"""Tests for matching service"""
import pytest
from microservices.ia2good.services.matching_service import (
    VolunteerMatchingService,
    calculate_distance_km
)


class TestVolunteerMatchingService:
    """Test suite for VolunteerMatchingService"""
    
    def test_calculate_match_score_high_match(self, sample_case, sample_volunteer):
        """Test that a well-matched volunteer gets a high score"""
        service = VolunteerMatchingService()
        score, reasons = service.calculate_match_score(sample_case, sample_volunteer)
        
        # Should get high score due to:
        # - Matching skills (medical, shelter)
        # - Close distance
        # - Available
        # - High reliability
        assert score >= 80.0, f"Expected high score, got {score}"
        assert 'skills_score' in reasons
        assert 'distance_score' in reasons
        assert 'availability_score' in reasons
        assert 'reliability_score' in reasons
        
    def test_calculate_match_score_components(self, sample_case, sample_volunteer):
        """Test individual score components"""
        service = VolunteerMatchingService()
        score, reasons = service.calculate_match_score(sample_case, sample_volunteer)
        
        # Skills should score high (has required skills + certifications)
        assert reasons['skills_score'] >= 20.0
        
        # Distance should score high (volunteers are close in Paris)
        assert reasons['distance_score'] >= 20.0
        
        # Availability should be 15 (available now)
        assert reasons['availability_score'] == 15.0
        
        # Reliability should score high (95.5%)
        assert reasons['reliability_score'] >= 14.0
    
    def test_skills_matching(self, sample_case, sample_volunteer):
        """Test skills matching calculation"""
        service = VolunteerMatchingService()
        skills_score = service._calculate_skills_score(sample_case, sample_volunteer)
        
        # Should get points for matching skills
        assert skills_score > 0
        # Max is 40 points
        assert skills_score <= 40.0
    
    def test_distance_calculation(self):
        """Test Haversine distance calculation"""
        # Paris to Paris (same location) = ~0 km
        distance = calculate_distance_km(48.8566, 2.3522, 48.8566, 2.3522)
        assert distance < 0.1
        
        # Paris to London (~344 km)
        distance = calculate_distance_km(48.8566, 2.3522, 51.5074, -0.1278)
        assert 340 < distance < 350
    
    def test_distance_scoring(self):
        """Test distance score calculation"""
        service = VolunteerMatchingService()
        
        case = {'location': {'latitude': 48.8566, 'longitude': 2.3522}}
        
        # Very close volunteer (<2km)
        volunteer_close = {'location': {'latitude': 48.8606, 'longitude': 2.3376}}
        score = service._calculate_distance_score(case, volunteer_close)
        assert score == 30.0
        
        # Far volunteer (>20km)
        volunteer_far = {'location': {'latitude': 49.0000, 'longitude': 2.8000}}
        score = service._calculate_distance_score(case, volunteer_far)
        assert score == 5.0
    
    def test_availability_scoring(self):
        """Test availability score calculation"""
        service = VolunteerMatchingService()
        
        # Available volunteer
        volunteer_available = {'availability_status': True}
        score = service._calculate_availability_score(volunteer_available)
        assert score == 15.0
        
        # Unavailable volunteer
        volunteer_unavailable = {'availability_status': False}
        score = service._calculate_availability_score(volunteer_unavailable)
        assert score == 5.0
    
    def test_reliability_scoring(self):
        """Test reliability score calculation"""
        service = VolunteerMatchingService()
        
        # Excellent reliability (>90%)
        volunteer_excellent = {'reliability_score': 95.0}
        score = service._calculate_reliability_score(volunteer_excellent)
        assert score >= 15.0  # Base + bonus
        
        # Poor reliability (<50%)
        volunteer_poor = {'reliability_score': 40.0}
        score = service._calculate_reliability_score(volunteer_poor)
        assert score <= 5.0  # Penalized
    
    def test_recommend_volunteers(self, sample_case, sample_volunteers_list):
        """Test volunteer recommendation"""
        service = VolunteerMatchingService()
        recommendations = service.recommend_volunteers(
            sample_case,
            sample_volunteers_list,
            top_n=3
        )
        
        # Should return all 3 volunteers
        assert len(recommendations) == 3
        
        # Should be sorted by score (descending)
        assert recommendations[0]['match_score'] >= recommendations[1]['match_score']
        assert recommendations[1]['match_score'] >= recommendations[2]['match_score']
        
        # First recommendation should be Marie (closest, matching skills)
        assert 'Marie' in recommendations[0]['volunteer_name']
    
    def test_can_auto_assign_high_score(self):
        """Test auto-assignment with high score"""
        service = VolunteerMatchingService()
        
        # High score, normal urgency
        assert service.can_auto_assign(85.0, urgency_level=5) is True
        
        # Medium score, normal urgency
        assert service.can_auto_assign(75.0, urgency_level=5) is False
        
        # Medium score, high urgency (more lenient threshold)
        assert service.can_auto_assign(75.0, urgency_level=9) is True
    
    def test_optimize_team(self, sample_case, sample_volunteers_list):
        """Test team optimization"""
        service = VolunteerMatchingService()
        
        required_skills = ['medical', 'shelter', 'transport']
        team = service.optimize_team(
            sample_case,
            sample_volunteers_list,
            required_skills,
            team_size=2
        )
        
        # Should return 2 volunteers
        assert len(team) <= 2
        
        # Should prioritize complementary skills
        team_skills = set()
        for volunteer in team:
            team_skills.update(volunteer.get('skills', []))
        
        # Team should have good skill coverage
        assert len(team_skills) > 0
    
    def test_optimize_team_empty_volunteers(self, sample_case):
        """Test team optimization with no volunteers"""
        service = VolunteerMatchingService()
        
        team = service.optimize_team(
            sample_case,
            [],
            ['medical'],
            team_size=2
        )
        
        assert len(team) == 0


class TestMatchingServiceEdgeCases:
    """Test edge cases and error handling"""
    
    def test_missing_location_data(self):
        """Test handling of missing location data"""
        service = VolunteerMatchingService()
        
        case = {'location': None}
        volunteer = {'location': None}
        
        # Should not crash, should return default score
        score = service._calculate_distance_score(case, volunteer)
        assert score == 10.0  # Default medium score
    
    def test_missing_skills_data(self):
        """Test handling of missing skills data"""
        service = VolunteerMatchingService()
        
        case = {'ai_classification': {}}
        volunteer = {'skills': []}
        
        # Should not crash, should return base score
        score = service._calculate_skills_score(case, volunteer)
        assert score == 20.0  # Base score when no skills specified
    
    def test_zero_volunteers(self, sample_case):
        """Test recommendation with zero volunteers"""
        service = VolunteerMatchingService()
        recommendations = service.recommend_volunteers(sample_case, [], top_n=10)
        
        assert len(recommendations) == 0


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
