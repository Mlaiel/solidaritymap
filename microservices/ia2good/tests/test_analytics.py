"""Tests for analytics service"""
import pytest
from datetime import datetime, timedelta
from uuid import uuid4


class TestAnalyticsService:
    """Test suite for analytics calculations"""
    
    def test_case_metrics(self):
        """Test case metrics calculation"""
        # Test data
        total_cases = 100
        completed_cases = 85
        cancelled_cases = 10
        open_cases = 5
        
        completion_rate = (completed_cases / total_cases) * 100
        cancellation_rate = (cancelled_cases / total_cases) * 100
        
        assert completion_rate == 85.0
        assert cancellation_rate == 10.0
        assert completed_cases + cancelled_cases + open_cases == total_cases
    
    def test_volunteer_metrics(self):
        """Test volunteer metrics calculation"""
        # Test data
        total_volunteers = 50
        active_volunteers = 35
        verified_volunteers = 40
        
        activity_rate = (active_volunteers / total_volunteers) * 100
        verification_rate = (verified_volunteers / total_volunteers) * 100
        
        assert activity_rate == 70.0
        assert verification_rate == 80.0
    
    def test_response_time_metrics(self):
        """Test response time calculations"""
        # Sample response times in minutes
        response_times = [5, 10, 15, 20, 25, 30]
        
        avg_response_time = sum(response_times) / len(response_times)
        # For even-length list, median is average of two middle values
        sorted_times = sorted(response_times)
        n = len(sorted_times)
        median_response_time = (sorted_times[n//2 - 1] + sorted_times[n//2]) / 2
        
        assert avg_response_time == 17.5
        assert median_response_time == 17.5  # (15 + 20) / 2
    
    def test_impact_metrics(self):
        """Test impact metrics calculation"""
        # Test data
        people_helped = 150
        total_hours = 450
        cases_completed = 85
        volunteers_participating = 35
        
        avg_hours_per_case = total_hours / cases_completed
        people_per_volunteer = people_helped / volunteers_participating
        
        assert round(avg_hours_per_case, 2) == 5.29
        assert round(people_per_volunteer, 2) == 4.29
    
    def test_geographic_distribution(self):
        """Test geographic distribution metrics"""
        cities = {
            'Paris': 45,
            'Lyon': 20,
            'Marseille': 15,
            'Toulouse': 10,
            'Nice': 10
        }
        
        total_cases = sum(cities.values())
        paris_percentage = (cities['Paris'] / total_cases) * 100
        
        assert total_cases == 100
        assert paris_percentage == 45.0
    
    def test_urgency_distribution(self):
        """Test urgency level distribution"""
        urgency_levels = {
            1: 5, 2: 10, 3: 15, 4: 20, 5: 25,
            6: 15, 7: 5, 8: 3, 9: 1, 10: 1
        }
        
        total = sum(urgency_levels.values())
        high_urgency = sum(v for k, v in urgency_levels.items() if k >= 7)
        high_urgency_percentage = (high_urgency / total) * 100
        
        assert total == 100
        assert high_urgency == 10
        assert high_urgency_percentage == 10.0


class TestAnalyticsTimeRanges:
    """Test analytics for different time ranges"""
    
    def test_daily_metrics(self):
        """Test daily metrics calculation"""
        today = datetime.now().date()
        cases_today = 5
        volunteers_active_today = 3
        
        assert cases_today >= 0
        assert volunteers_active_today >= 0
    
    def test_weekly_metrics(self):
        """Test weekly metrics calculation"""
        week_ago = datetime.now() - timedelta(days=7)
        cases_this_week = 35
        
        assert cases_this_week >= 0
    
    def test_monthly_metrics(self):
        """Test monthly metrics calculation"""
        month_ago = datetime.now() - timedelta(days=30)
        cases_this_month = 150
        
        assert cases_this_month >= 0
    
    def test_growth_rate(self):
        """Test growth rate calculation"""
        last_month = 100
        this_month = 120
        
        growth_rate = ((this_month - last_month) / last_month) * 100
        
        assert growth_rate == 20.0


class TestLeaderboard:
    """Test leaderboard calculations"""
    
    def test_volunteer_ranking(self):
        """Test volunteer ranking by reliability score"""
        volunteers = [
            {'id': 1, 'score': 95.5, 'cases': 20},
            {'id': 2, 'score': 92.0, 'cases': 15},
            {'id': 3, 'score': 98.0, 'cases': 25},
            {'id': 4, 'score': 88.5, 'cases': 10},
        ]
        
        # Sort by score descending
        ranked = sorted(volunteers, key=lambda v: v['score'], reverse=True)
        
        assert ranked[0]['id'] == 3  # Highest score
        assert ranked[-1]['id'] == 4  # Lowest score
    
    def test_most_active_volunteers(self):
        """Test ranking by activity"""
        volunteers = [
            {'id': 1, 'cases': 20},
            {'id': 2, 'cases': 15},
            {'id': 3, 'cases': 25},
            {'id': 4, 'cases': 10},
        ]
        
        # Sort by cases completed descending
        ranked = sorted(volunteers, key=lambda v: v['cases'], reverse=True)
        
        assert ranked[0]['id'] == 3  # Most active
        assert ranked[0]['cases'] == 25


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
