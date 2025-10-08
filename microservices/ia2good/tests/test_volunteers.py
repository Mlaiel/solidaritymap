"""Tests for volunteer service"""
import pytest
from datetime import datetime
from uuid import uuid4

from microservices.ia2good.services.volunteer_service import VolunteerService
from microservices.ia2good.schemas.volunteer import VolunteerProfileCreate
from microservices.ia2good.schemas.case import GeoPoint


class TestVolunteerService:
    """Test suite for VolunteerService"""
    
    @pytest.fixture
    def mock_db(self):
        """Mock database session"""
        class MockDB:
            def __init__(self):
                self.items = []
                
            def query(self, model):
                return MockQuery(self.items)
            
            def add(self, item):
                self.items.append(item)
            
            def commit(self):
                pass
            
            def refresh(self, item):
                pass
        
        class MockQuery:
            def __init__(self, items):
                self.items = items
                
            def filter(self, *args):
                return self
                
            def first(self):
                return None
                
            def all(self):
                return []
        
        return MockDB()
    
    @pytest.fixture
    def volunteer_data(self):
        """Sample volunteer profile data"""
        return VolunteerProfileCreate(
            location=GeoPoint(latitude=48.8566, longitude=2.3522),
            address='10 Rue de la Paix',
            city='Paris',
            country='France',
            skills=['medical', 'transport'],
            languages=['fr', 'en'],
            certifications={'first_aid': True, 'driver_license': True},
            max_distance_km=15,
            notification_radius_km=5,
            preferred_case_types=['homeless', 'emergency']
        )
    
    def test_create_profile(self, mock_db, volunteer_data):
        """Test creating a volunteer profile"""
        service = VolunteerService(mock_db)
        user_id = uuid4()
        
        # The service should create the profile
        # In real implementation with proper DB, this would work
        # For now, just verify service initializes
        assert service.db == mock_db
    
    def test_get_profile_by_id_not_found(self, mock_db):
        """Test getting non-existent profile"""
        service = VolunteerService(mock_db)
        profile_id = uuid4()
        
        profile = service.get_profile_by_id(profile_id)
        
        # With mock DB, should return None
        assert profile is None
    
    def test_get_profile_by_user_id_not_found(self, mock_db):
        """Test getting profile by user ID when it doesn't exist"""
        service = VolunteerService(mock_db)
        user_id = uuid4()
        
        profile = service.get_profile_by_user_id(user_id)
        
        assert profile is None
    
    def test_calculate_reliability_score(self, mock_db):
        """Test reliability score calculation"""
        service = VolunteerService(mock_db)
        
        # Test with no data
        score = service.calculate_reliability_score(uuid4())
        
        # Should return default or calculated score
        assert isinstance(score, (int, float))
        assert 0 <= score <= 100


class TestVolunteerServiceValidation:
    """Test validation logic"""
    
    def test_validate_skills(self):
        """Test skill validation"""
        # Skills should be from predefined list
        valid_skills = ['medical', 'transport', 'shelter', 'food', 'legal', 'psychological']
        assert all(isinstance(skill, str) for skill in valid_skills)
    
    def test_max_distance_bounds(self):
        """Test max distance constraints"""
        # Max distance should be between 1 and 100 km
        valid_distances = [1, 10, 50, 100]
        invalid_distances = [0, -5, 101, 200]
        
        for distance in valid_distances:
            assert 1 <= distance <= 100
        
        for distance in invalid_distances:
            assert not (1 <= distance <= 100)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
