"""
Unit tests for Analytics Services
Tests event collector, metrics aggregator, and dashboard API
"""
import pytest
from unittest.mock import Mock, MagicMock, patch, AsyncMock
import sys
import os
from datetime import datetime, timedelta

# Add shared-services to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../shared-services'))

from analytics.event_collector import EventCollector
from analytics.metrics_aggregator import MetricsAggregator
from analytics.dashboard_api import DashboardAPI


class TestEventCollector:
    """Test suite for Event Collector"""
    
    def test_init(self, mock_env_vars):
        """Test EventCollector initialization"""
        collector = EventCollector()
        assert collector is not None
    
    @pytest.mark.asyncio
    async def test_collect_event(self, mock_env_vars, sample_user_id):
        """Test collecting an event"""
        collector = EventCollector()
        
        event_data = {
            'event_type': 'user_login',
            'user_id': sample_user_id,
            'timestamp': datetime.utcnow().isoformat(),
            'metadata': {'device': 'mobile', 'ip': '192.168.1.1'}
        }
        
        result = await collector.collect_event(event_data)
        
        assert result is not None
        assert result['success'] is True
        assert 'event_id' in result
    
    @pytest.mark.asyncio
    async def test_collect_user_action(self, mock_env_vars, sample_user_id):
        """Test collecting user action event"""
        collector = EventCollector()
        
        result = await collector.collect_user_action(
            user_id=sample_user_id,
            action='case_created',
            module='ia2good',
            details={'case_id': 'case-123', 'priority': 'high'}
        )
        
        assert result['success'] is True
    
    @pytest.mark.asyncio
    async def test_collect_system_event(self, mock_env_vars):
        """Test collecting system event"""
        collector = EventCollector()
        
        result = await collector.collect_system_event(
            event_type='service_started',
            service_name='authentication',
            severity='info'
        )
        
        assert result['success'] is True
    
    @pytest.mark.asyncio
    async def test_batch_collect_events(self, mock_env_vars):
        """Test batch collection of multiple events"""
        collector = EventCollector()
        
        events = [
            {'event_type': 'page_view', 'page': '/dashboard'},
            {'event_type': 'button_click', 'button_id': 'submit'},
            {'event_type': 'form_submit', 'form_id': 'contact'}
        ]
        
        result = await collector.batch_collect(events)
        
        assert result['success'] is True
        assert result['collected_count'] == 3
    
    @pytest.mark.asyncio
    async def test_validate_event_schema(self, mock_env_vars):
        """Test event schema validation"""
        collector = EventCollector()
        
        # Valid event
        valid_event = {
            'event_type': 'user_login',
            'timestamp': datetime.utcnow().isoformat(),
            'user_id': 'user-123'
        }
        is_valid = collector.validate_event(valid_event)
        assert is_valid is True
        
        # Invalid event (missing required fields)
        invalid_event = {
            'event_type': 'user_login'
            # Missing timestamp and user_id
        }
        is_valid = collector.validate_event(invalid_event)
        assert is_valid is False
    
    @pytest.mark.asyncio
    async def test_get_events_by_user(self, mock_env_vars, sample_user_id):
        """Test retrieving events for a specific user"""
        collector = EventCollector()
        
        # Mock database query
        with patch.object(collector, 'db') as mock_db:
            mock_db.query.return_value.filter.return_value.all.return_value = [
                Mock(event_type='login', timestamp=datetime.utcnow()),
                Mock(event_type='case_created', timestamp=datetime.utcnow())
            ]
            
            events = await collector.get_user_events(
                user_id=sample_user_id,
                start_date=datetime.utcnow() - timedelta(days=7)
            )
            
            assert len(events) == 2


class TestMetricsAggregator:
    """Test suite for Metrics Aggregator"""
    
    def test_init(self, mock_env_vars):
        """Test MetricsAggregator initialization"""
        aggregator = MetricsAggregator()
        assert aggregator is not None
    
    @pytest.mark.asyncio
    async def test_aggregate_daily_metrics(self, mock_env_vars):
        """Test daily metrics aggregation"""
        aggregator = MetricsAggregator()
        
        date = datetime.utcnow().date()
        
        with patch.object(aggregator, '_fetch_events') as mock_fetch:
            mock_fetch.return_value = [
                {'event_type': 'login', 'user_id': 'user1'},
                {'event_type': 'login', 'user_id': 'user2'},
                {'event_type': 'case_created', 'user_id': 'user1'}
            ]
            
            metrics = await aggregator.aggregate_daily(date)
            
            assert metrics is not None
            assert 'total_events' in metrics
            assert 'unique_users' in metrics
            assert metrics['total_events'] == 3
    
    @pytest.mark.asyncio
    async def test_calculate_active_users(self, mock_env_vars):
        """Test calculating active users"""
        aggregator = MetricsAggregator()
        
        with patch.object(aggregator, '_fetch_events') as mock_fetch:
            mock_fetch.return_value = [
                {'user_id': 'user1'},
                {'user_id': 'user2'},
                {'user_id': 'user1'}  # Duplicate, should count once
            ]
            
            active_users = await aggregator.calculate_active_users(
                start_date=datetime.utcnow() - timedelta(days=7),
                end_date=datetime.utcnow()
            )
            
            assert active_users == 2
    
    @pytest.mark.asyncio
    async def test_calculate_conversion_rate(self, mock_env_vars):
        """Test conversion rate calculation"""
        aggregator = MetricsAggregator()
        
        conversion_rate = aggregator.calculate_conversion_rate(
            conversions=25,
            total_visitors=100
        )
        
        assert conversion_rate == 25.0
    
    @pytest.mark.asyncio
    async def test_aggregate_by_module(self, mock_env_vars):
        """Test aggregation by module"""
        aggregator = MetricsAggregator()
        
        with patch.object(aggregator, '_fetch_events') as mock_fetch:
            mock_fetch.return_value = [
                {'module': 'ia2good', 'event_type': 'case_created'},
                {'module': 'ia2good', 'event_type': 'volunteer_assigned'},
                {'module': 'guardian', 'event_type': 'alert_created'},
                {'module': 'eduverify', 'event_type': 'verification_requested'}
            ]
            
            metrics = await aggregator.aggregate_by_module(
                start_date=datetime.utcnow() - timedelta(days=1)
            )
            
            assert 'ia2good' in metrics
            assert 'guardian' in metrics
            assert 'eduverify' in metrics
            assert metrics['ia2good']['event_count'] == 2
    
    @pytest.mark.asyncio
    async def test_calculate_retention_rate(self, mock_env_vars):
        """Test retention rate calculation"""
        aggregator = MetricsAggregator()
        
        with patch.object(aggregator, '_get_cohort_users') as mock_cohort, \
             patch.object(aggregator, '_get_returning_users') as mock_returning:
            mock_cohort.return_value = ['user1', 'user2', 'user3', 'user4']
            mock_returning.return_value = ['user1', 'user3']
            
            retention_rate = await aggregator.calculate_retention_rate(
                cohort_date=datetime.utcnow() - timedelta(days=30),
                return_date=datetime.utcnow()
            )
            
            assert retention_rate == 50.0  # 2 out of 4 users returned


class TestDashboardAPI:
    """Test suite for Dashboard API"""
    
    def test_init(self, mock_env_vars):
        """Test DashboardAPI initialization"""
        api = DashboardAPI()
        assert api is not None
    
    @pytest.mark.asyncio
    async def test_get_overview_stats(self, mock_env_vars):
        """Test getting overview statistics"""
        api = DashboardAPI()
        
        with patch.object(api, 'metrics_aggregator') as mock_aggregator:
            mock_aggregator.get_total_users.return_value = 1000
            mock_aggregator.get_active_users.return_value = 250
            mock_aggregator.get_total_events.return_value = 50000
            
            stats = await api.get_overview_stats()
            
            assert 'total_users' in stats
            assert 'active_users' in stats
            assert 'total_events' in stats
            assert stats['total_users'] == 1000
    
    @pytest.mark.asyncio
    async def test_get_module_stats(self, mock_env_vars):
        """Test getting statistics for specific module"""
        api = DashboardAPI()
        
        with patch.object(api, 'event_collector') as mock_collector:
            mock_collector.get_events_by_module.return_value = [
                {'event_type': 'case_created'},
                {'event_type': 'volunteer_assigned'}
            ]
            
            stats = await api.get_module_stats(module='ia2good')
            
            assert stats is not None
            assert 'module' in stats
            assert stats['module'] == 'ia2good'
    
    @pytest.mark.asyncio
    async def test_get_time_series_data(self, mock_env_vars):
        """Test getting time series data"""
        api = DashboardAPI()
        
        with patch.object(api, 'metrics_aggregator') as mock_aggregator:
            mock_aggregator.aggregate_by_day.return_value = [
                {'date': '2024-01-01', 'count': 100},
                {'date': '2024-01-02', 'count': 150},
                {'date': '2024-01-03', 'count': 120}
            ]
            
            data = await api.get_time_series(
                metric='events',
                start_date=datetime.utcnow() - timedelta(days=7),
                end_date=datetime.utcnow()
            )
            
            assert len(data) == 3
            assert data[0]['count'] == 100
    
    @pytest.mark.asyncio
    async def test_get_user_activity(self, mock_env_vars, sample_user_id):
        """Test getting user activity data"""
        api = DashboardAPI()
        
        with patch.object(api, 'event_collector') as mock_collector:
            mock_collector.get_user_events.return_value = [
                {'event_type': 'login', 'timestamp': datetime.utcnow()},
                {'event_type': 'page_view', 'timestamp': datetime.utcnow()}
            ]
            
            activity = await api.get_user_activity(user_id=sample_user_id)
            
            assert len(activity) == 2
    
    @pytest.mark.asyncio
    async def test_export_metrics(self, mock_env_vars):
        """Test exporting metrics to file"""
        api = DashboardAPI()
        
        with patch.object(api, 'metrics_aggregator') as mock_aggregator:
            mock_aggregator.get_all_metrics.return_value = {
                'daily_active_users': 100,
                'total_events': 5000
            }
            
            result = await api.export_metrics(
                format='json',
                start_date=datetime.utcnow() - timedelta(days=30),
                end_date=datetime.utcnow()
            )
            
            assert result is not None
            assert 'success' in result
    
    @pytest.mark.asyncio
    async def test_get_real_time_metrics(self, mock_env_vars):
        """Test getting real-time metrics"""
        api = DashboardAPI()
        
        with patch.object(api, 'event_collector') as mock_collector:
            mock_collector.get_recent_events.return_value = [
                {'event_type': 'login', 'timestamp': datetime.utcnow()},
                {'event_type': 'case_created', 'timestamp': datetime.utcnow()}
            ]
            
            metrics = await api.get_real_time_metrics()
            
            assert 'recent_events' in metrics
            assert len(metrics['recent_events']) == 2
