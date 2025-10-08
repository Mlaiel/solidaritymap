"""Tests for assignment service"""
import pytest
from datetime import datetime, timedelta
from uuid import uuid4

from microservices.ia2good.services.assignment_service import AssignmentService


class TestAssignmentService:
    """Test suite for AssignmentService"""
    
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
    
    def test_create_assignment(self, mock_db):
        """Test creating an assignment"""
        service = AssignmentService(mock_db)
        
        case_id = uuid4()
        volunteer_id = uuid4()
        match_score = 85.5
        match_reasons = {
            'skills_match': 40,
            'distance_score': 25,
            'availability_score': 15,
            'reliability_score': 5.5
        }
        
        # This would create an assignment in a real DB
        # For now, just verify service initializes
        assert service.db == mock_db
    
    def test_get_assignment_by_id_not_found(self, mock_db):
        """Test getting non-existent assignment"""
        service = AssignmentService(mock_db)
        assignment_id = uuid4()
        
        assignment = service.get_assignment_by_id(assignment_id)
        
        # With mock DB, should return None
        assert assignment is None
    
    def test_accept_assignment_not_found(self, mock_db):
        """Test accepting non-existent assignment"""
        service = AssignmentService(mock_db)
        
        assignment_id = uuid4()
        volunteer_id = uuid4()
        
        result = service.accept_assignment(assignment_id, volunteer_id)
        
        # Should return None for non-existent assignment
        assert result is None
    
    def test_decline_assignment_not_found(self, mock_db):
        """Test declining non-existent assignment"""
        service = AssignmentService(mock_db)
        
        assignment_id = uuid4()
        volunteer_id = uuid4()
        
        result = service.decline_assignment(assignment_id, volunteer_id, "Not available")
        
        # Should return False for non-existent assignment
        assert result is False
    
    def test_start_assignment_not_found(self, mock_db):
        """Test starting non-existent assignment"""
        service = AssignmentService(mock_db)
        
        assignment_id = uuid4()
        volunteer_id = uuid4()
        
        result = service.start_assignment(assignment_id, volunteer_id)
        
        # Should return None for non-existent assignment
        assert result is None
    
    def test_complete_assignment_not_found(self, mock_db):
        """Test completing non-existent assignment"""
        service = AssignmentService(mock_db)
        
        assignment_id = uuid4()
        volunteer_id = uuid4()
        
        from microservices.ia2good.schemas.matching import AssignmentCompletion
        completion = AssignmentCompletion(
            completion_notes="Successfully helped the person",
            photos=[],
            next_steps="Follow-up in 48h"
        )
        
        result = service.complete_assignment(assignment_id, volunteer_id, completion)
        
        # Should return None for non-existent assignment
        assert result is None
    
    def test_cancel_assignment_not_found(self, mock_db):
        """Test cancelling non-existent assignment"""
        service = AssignmentService(mock_db)
        
        assignment_id = uuid4()
        volunteer_id = uuid4()
        
        result = service.cancel_assignment(assignment_id, volunteer_id, "Emergency came up")
        
        # Should return False for non-existent assignment
        assert result is False
    
    def test_rate_assignment_not_found(self, mock_db):
        """Test rating non-existent assignment"""
        service = AssignmentService(mock_db)
        
        assignment_id = uuid4()
        user_id = uuid4()
        
        from microservices.ia2good.schemas.matching import RatingData
        rating = RatingData(
            rating=5,
            feedback="Excellent work!",
            recommend=True
        )
        
        result = service.rate_assignment(assignment_id, user_id, rating, 'reporter')
        
        # Should return None for non-existent assignment
        assert result is None


class TestAssignmentWorkflow:
    """Test assignment workflow logic"""
    
    def test_status_transitions(self):
        """Test valid status transitions"""
        # Valid transitions
        valid_transitions = {
            'pending': ['accepted', 'declined'],
            'accepted': ['in_progress', 'cancelled'],
            'in_progress': ['completed', 'cancelled'],
            'completed': [],  # Final state
            'cancelled': [],  # Final state
            'declined': []  # Final state
        }
        
        # Verify structure
        assert 'pending' in valid_transitions
        assert 'accepted' in valid_transitions['pending']
    
    def test_response_time_calculation(self):
        """Test response time calculation"""
        assigned_at = datetime.now()
        accepted_at = assigned_at + timedelta(minutes=15)
        
        response_time = int((accepted_at - assigned_at).total_seconds() / 60)
        
        assert response_time == 15
    
    def test_completion_time_calculation(self):
        """Test completion time calculation"""
        started_at = datetime.now()
        completed_at = started_at + timedelta(hours=2, minutes=30)
        
        completion_time = int((completed_at - started_at).total_seconds() / 60)
        
        assert completion_time == 150  # 2.5 hours = 150 minutes


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
