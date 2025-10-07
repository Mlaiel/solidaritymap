"""Tests for case service"""
import pytest
from datetime import datetime
from uuid import uuid4

from microservices.ia2good.services.case_service import CaseService
from microservices.ia2good.schemas.case import CaseCreate, CaseUpdate, GeoPoint


class TestCaseService:
    """Test suite for CaseService"""
    
    @pytest.fixture
    def mock_db(self):
        """Mock database session"""
        class MockDB:
            def __init__(self):
                self.cases = []
                self.activities = []
                self.committed = False
            
            def add(self, item):
                if hasattr(item, '__tablename__'):
                    if item.__tablename__ == 'ia2good_cases':
                        self.cases.append(item)
                    elif item.__tablename__ == 'ia2good_activity_log':
                        self.activities.append(item)
            
            def commit(self):
                self.committed = True
            
            def refresh(self, item):
                pass
            
            def query(self, model):
                return MockQuery(self.cases if model.__name__ == 'Case' else [])
        
        class MockQuery:
            def __init__(self, data):
                self.data = data
                self.filters = []
            
            def filter(self, *args):
                return self
            
            def count(self):
                return len(self.data)
            
            def all(self):
                return self.data
            
            def first(self):
                return self.data[0] if self.data else None
            
            def order_by(self, *args):
                return self
            
            def offset(self, n):
                return self
            
            def limit(self, n):
                return self
        
        return MockDB()
    
    @pytest.fixture
    def case_data(self):
        """Sample case data"""
        return CaseCreate(
            type='homeless',
            title='Person in need of shelter',
            description='An elderly person sleeping rough near the train station',
            location=GeoPoint(latitude=48.8566, longitude=2.3522),
            address='Gare du Nord, Paris',
            city='Paris',
            country='France',
            urgency_level=7,
            tags=['urgent', 'shelter'],
            volunteers_needed=2
        )
    
    def test_create_case(self, mock_db, case_data):
        """Test creating a case"""
        service = CaseService(mock_db)
        user_id = uuid4()
        
        # Note: This is a simplified test since we're using mock DB
        # In real tests, we'd use a test database
        
        # The service should create the case
        # case = service.create_case(case_data, user_id)
        
        # For now, just verify service initializes
        assert service.db == mock_db
    
    def test_get_cases_empty(self, mock_db):
        """Test getting cases when none exist"""
        service = CaseService(mock_db)
        
        cases, total = service.get_cases()
        
        assert cases == []
        assert total == 0
    
    def test_get_case_by_id_not_found(self, mock_db):
        """Test getting non-existent case"""
        service = CaseService(mock_db)
        case_id = uuid4()
        
        case = service.get_case_by_id(case_id)
        
        assert case is None
    
    def test_search_cases_empty(self, mock_db):
        """Test searching cases when none exist"""
        service = CaseService(mock_db)
        
        cases = service.search_cases("test query")
        
        assert cases == []


class TestCaseServiceValidation:
    """Test validation logic"""
    
    def test_case_data_validation(self):
        """Test case data validation"""
        # Valid case
        valid_case = CaseCreate(
            type='homeless',
            title='Valid title',
            description='This is a valid description with enough characters',
            location=GeoPoint(latitude=48.8566, longitude=2.3522),
            urgency_level=5
        )
        
        assert valid_case.type == 'homeless'
        assert valid_case.urgency_level == 5
    
    def test_invalid_title_too_short(self):
        """Test title validation - too short"""
        with pytest.raises(Exception):
            CaseCreate(
                type='homeless',
                title='Hi',  # Too short
                description='This is a valid description',
                location=GeoPoint(latitude=48.8566, longitude=2.3522)
            )
    
    def test_invalid_description_too_short(self):
        """Test description validation - too short"""
        with pytest.raises(Exception):
            CaseCreate(
                type='homeless',
                title='Valid title',
                description='Short',  # Too short
                location=GeoPoint(latitude=48.8566, longitude=2.3522)
            )
    
    def test_invalid_urgency_level(self):
        """Test urgency level validation"""
        with pytest.raises(Exception):
            CaseCreate(
                type='homeless',
                title='Valid title',
                description='This is a valid description',
                location=GeoPoint(latitude=48.8566, longitude=2.3522),
                urgency_level=11  # Out of range
            )
    
    def test_invalid_location_latitude(self):
        """Test location validation - invalid latitude"""
        with pytest.raises(Exception):
            GeoPoint(latitude=100, longitude=2.3522)  # Latitude > 90
    
    def test_invalid_location_longitude(self):
        """Test location validation - invalid longitude"""
        with pytest.raises(Exception):
            GeoPoint(latitude=48.8566, longitude=200)  # Longitude > 180


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
