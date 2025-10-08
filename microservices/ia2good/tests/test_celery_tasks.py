"""
Tests for IA2GOOD Celery tasks
"""
import pytest
from datetime import datetime, timedelta
from unittest.mock import Mock, patch, MagicMock

# Import tasks
from microservices.ia2good.tasks.notification_tasks import (
    notify_volunteers_nearby,
    notify_assignment_accepted,
    notify_case_completed,
    notify_rating_request,
    notify_case_cancelled,
    cleanup_old_notifications
)
from microservices.ia2good.tasks.ai_tasks import (
    classify_case_async,
    analyze_case_photos,
    detect_duplicate_cases,
    reindex_case_search
)
from microservices.ia2good.tasks.analytics_tasks import (
    aggregate_daily_metrics,
    update_volunteer_statistics,
    calculate_matching_metrics,
    generate_impact_report,
    cleanup_old_analytics
)


class TestNotificationTasks:
    """Test notification tasks"""
    
    def test_notify_volunteers_nearby(self):
        """Test notifying volunteers about a new case"""
        result = notify_volunteers_nearby(
            case_id="123e4567-e89b-12d3-a456-426614174000",
            case_title="Personne sans abri dans le froid",
            case_type="homeless",
            urgency_level=8,
            location={"lat": 48.8566, "lng": 2.3522},
            volunteer_ids=["vol1", "vol2", "vol3"]
        )
        
        assert result is not None
        assert isinstance(result, dict)
        assert 'total_volunteers' in result
        assert result['total_volunteers'] == 3
    
    def test_notify_assignment_accepted(self):
        """Test notifying reporter that volunteer accepted"""
        result = notify_assignment_accepted(
            assignment_id="assignment123",
            case_id="case123",
            case_title="Aide urgente nécessaire",
            volunteer_name="Jean Dupont",
            reporter_id="reporter123",
            estimated_arrival_minutes=15
        )
        
        assert result is True
    
    def test_notify_case_completed(self):
        """Test notifying reporter that case is completed"""
        result = notify_case_completed(
            case_id="case123",
            case_title="Aide apportée",
            volunteer_name="Marie Martin",
            reporter_id="reporter123",
            completion_notes="Personne prise en charge avec succès"
        )
        
        assert result is True
    
    def test_notify_rating_request(self):
        """Test requesting rating for assignment"""
        result = notify_rating_request(
            assignment_id="assignment123",
            case_id="case123",
            case_title="Intervention",
            volunteer_id="vol123",
            rater_id="reporter123",
            rater_type="reporter"
        )
        
        assert result is True
    
    def test_notify_case_cancelled(self):
        """Test notifying volunteers about cancelled case"""
        result = notify_case_cancelled(
            case_id="case123",
            case_title="Cas annulé",
            volunteer_ids=["vol1", "vol2"],
            reason="Plus nécessaire"
        )
        
        assert isinstance(result, dict)
        assert 'sent' in result
        assert 'failed' in result
    
    def test_cleanup_old_notifications(self):
        """Test cleaning up old notifications"""
        result = cleanup_old_notifications()
        
        assert isinstance(result, dict)
        assert 'deleted' in result


class TestAITasks:
    """Test AI processing tasks"""
    
    def test_classify_case_async(self):
        """Test async case classification"""
        result = classify_case_async(
            case_id="case123",
            title="Personne SDF à aider",
            description="Une personne sans abri a besoin d'aide urgente pour trouver un abri",
            case_type=None
        )
        
        assert isinstance(result, dict)
        # May be empty if AI service not available, but should not raise error
    
    def test_analyze_case_photos(self):
        """Test photo analysis"""
        result = analyze_case_photos(
            case_id="case123",
            photo_urls=["https://example.com/photo1.jpg", "https://example.com/photo2.jpg"]
        )
        
        assert isinstance(result, dict)
        if 'photos_analyzed' in result:
            assert result['photos_analyzed'] == 2
    
    def test_analyze_case_photos_empty(self):
        """Test photo analysis with no photos"""
        result = analyze_case_photos(
            case_id="case123",
            photo_urls=[]
        )
        
        assert isinstance(result, dict)
        assert 'analyzed' in result
        assert result['analyzed'] is False
    
    def test_detect_duplicate_cases(self):
        """Test duplicate case detection"""
        result = detect_duplicate_cases(
            case_id="case123",
            location={"lat": 48.8566, "lng": 2.3522},
            title="SDF à aider",
            description="Personne sans abri"
        )
        
        assert isinstance(result, list)
    
    def test_reindex_case_search_single(self):
        """Test reindexing single case"""
        result = reindex_case_search(case_id="case123")
        
        assert isinstance(result, dict)
        assert 'reindexed' in result
        assert result['case_id'] == "case123"
    
    def test_reindex_case_search_all(self):
        """Test reindexing all cases"""
        result = reindex_case_search(case_id=None)
        
        assert isinstance(result, dict)
        assert 'reindexed' in result


class TestAnalyticsTasks:
    """Test analytics tasks"""
    
    def test_aggregate_daily_metrics(self):
        """Test daily metrics aggregation"""
        result = aggregate_daily_metrics(date="2025-01-15")
        
        assert isinstance(result, dict)
        assert 'date' in result
        assert 'cases' in result
        assert 'volunteers' in result
        assert 'performance' in result
    
    def test_aggregate_daily_metrics_no_date(self):
        """Test daily metrics aggregation with no date (defaults to yesterday)"""
        result = aggregate_daily_metrics(date=None)
        
        assert isinstance(result, dict)
        assert 'date' in result
        # Should be yesterday's date
        yesterday = (datetime.utcnow() - timedelta(days=1)).date().isoformat()
        assert result['date'] == yesterday
    
    def test_update_volunteer_statistics_single(self):
        """Test updating single volunteer statistics"""
        result = update_volunteer_statistics(volunteer_id="vol123")
        
        assert isinstance(result, dict)
        assert 'updated' in result
    
    def test_update_volunteer_statistics_all(self):
        """Test updating all volunteer statistics"""
        result = update_volunteer_statistics(volunteer_id=None)
        
        assert isinstance(result, dict)
        assert 'updated' in result
        assert 'timestamp' in result
    
    def test_calculate_matching_metrics(self):
        """Test calculating matching algorithm metrics"""
        result = calculate_matching_metrics(period_hours=24)
        
        assert isinstance(result, dict)
        assert 'period_hours' in result
        assert result['period_hours'] == 24
        assert 'acceptance_rate' in result
        assert 'avg_match_score' in result
    
    def test_calculate_matching_metrics_custom_period(self):
        """Test calculating matching metrics for custom period"""
        result = calculate_matching_metrics(period_hours=48)
        
        assert isinstance(result, dict)
        assert result['period_hours'] == 48
    
    def test_generate_impact_report(self):
        """Test generating monthly impact report"""
        result = generate_impact_report(month="2025-01")
        
        assert isinstance(result, dict)
        assert 'month' in result
        assert result['month'] == "2025-01"
        assert 'cases' in result
        assert 'volunteers' in result
        assert 'impact' in result
    
    def test_generate_impact_report_no_month(self):
        """Test generating impact report with no month (defaults to last month)"""
        result = generate_impact_report(month=None)
        
        assert isinstance(result, dict)
        assert 'month' in result
        # Should be last month
    
    def test_cleanup_old_analytics(self):
        """Test cleaning up old analytics data"""
        result = cleanup_old_analytics(retention_days=365)
        
        assert isinstance(result, dict)
        assert 'deleted' in result
        assert 'retention_days' in result
        assert result['retention_days'] == 365


class TestTaskIntegration:
    """Test task integration and workflow"""
    
    def test_case_creation_workflow(self):
        """Test complete workflow when a case is created"""
        case_id = "new_case_123"
        
        # 1. Classify case asynchronously
        classification = classify_case_async(
            case_id=case_id,
            title="Aide urgente",
            description="Personne SDF besoin abri immédiat",
            case_type="homeless"
        )
        
        # 2. Notify nearby volunteers
        notification_result = notify_volunteers_nearby(
            case_id=case_id,
            case_title="Aide urgente",
            case_type="homeless",
            urgency_level=9,
            location={"lat": 48.8566, "lng": 2.3522},
            volunteer_ids=["vol1", "vol2"]
        )
        
        assert notification_result['total_volunteers'] == 2
    
    def test_assignment_completion_workflow(self):
        """Test workflow when assignment is completed"""
        assignment_id = "assignment123"
        case_id = "case123"
        
        # 1. Notify completion
        completed = notify_case_completed(
            case_id=case_id,
            case_title="Aide apportée",
            volunteer_name="Jean",
            reporter_id="reporter123"
        )
        assert completed is True
        
        # 2. Request rating
        rating_requested = notify_rating_request(
            assignment_id=assignment_id,
            case_id=case_id,
            case_title="Aide apportée",
            volunteer_id="vol123",
            rater_id="reporter123",
            rater_type="reporter"
        )
        assert rating_requested is True
        
        # 3. Update volunteer statistics
        stats_updated = update_volunteer_statistics(volunteer_id="vol123")
        assert stats_updated['updated'] >= 0


# Run tests if executed directly
if __name__ == '__main__':
    pytest.main([__file__, '-v'])
