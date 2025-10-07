"""Analytics service for IA2GOOD platform"""

from .event_collector import EventCollector, track_event
from .metrics_aggregator import MetricsAggregator, aggregate_metrics
from .dashboard_api import get_dashboard_stats

__all__ = [
    "EventCollector",
    "track_event",
    "MetricsAggregator",
    "aggregate_metrics",
    "get_dashboard_stats",
]
