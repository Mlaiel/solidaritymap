"""Metrics aggregator for analytics"""

from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from collections import defaultdict
import logging

logger = logging.getLogger(__name__)


class MetricsAggregator:
    """Aggregate metrics for analytics dashboards"""
    
    def __init__(self):
        """Initialize metrics aggregator"""
        # In-memory storage for metrics (use Redis/TimescaleDB in production)
        self.metrics: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    
    def record_metric(
        self,
        metric_name: str,
        value: float,
        tags: Optional[Dict[str, str]] = None,
        timestamp: Optional[datetime] = None
    ):
        """
        Record a metric value
        
        Args:
            metric_name: Name of the metric
            value: Metric value
            tags: Optional tags for grouping
            timestamp: Metric timestamp (defaults to now)
        """
        metric = {
            "value": value,
            "tags": tags or {},
            "timestamp": timestamp or datetime.now()
        }
        
        self.metrics[metric_name].append(metric)
        logger.debug(f"Recorded metric: {metric_name} = {value}")
    
    def get_metric_stats(
        self,
        metric_name: str,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        tags: Optional[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """
        Get statistics for a metric
        
        Args:
            metric_name: Name of the metric
            start_time: Start of time range
            end_time: End of time range
            tags: Optional tags to filter by
            
        Returns:
            Dictionary with metric statistics
        """
        if metric_name not in self.metrics:
            return {
                "count": 0,
                "sum": 0,
                "avg": 0,
                "min": 0,
                "max": 0
            }
        
        # Filter by time range
        metrics = self.metrics[metric_name]
        
        if start_time:
            metrics = [m for m in metrics if m["timestamp"] >= start_time]
        
        if end_time:
            metrics = [m for m in metrics if m["timestamp"] <= end_time]
        
        # Filter by tags
        if tags:
            metrics = [
                m for m in metrics
                if all(m["tags"].get(k) == v for k, v in tags.items())
            ]
        
        if not metrics:
            return {
                "count": 0,
                "sum": 0,
                "avg": 0,
                "min": 0,
                "max": 0
            }
        
        values = [m["value"] for m in metrics]
        
        return {
            "count": len(values),
            "sum": sum(values),
            "avg": sum(values) / len(values),
            "min": min(values),
            "max": max(values)
        }
    
    def get_time_series(
        self,
        metric_name: str,
        start_time: datetime,
        end_time: datetime,
        interval: str = "1h",
        tags: Optional[Dict[str, str]] = None
    ) -> List[Dict[str, Any]]:
        """
        Get time series data for a metric
        
        Args:
            metric_name: Name of the metric
            start_time: Start of time range
            end_time: End of time range
            interval: Time interval (e.g., '1h', '1d')
            tags: Optional tags to filter by
            
        Returns:
            List of time series data points
        """
        if metric_name not in self.metrics:
            return []
        
        # Parse interval
        interval_seconds = self._parse_interval(interval)
        
        # Get filtered metrics
        metrics = self.metrics[metric_name]
        metrics = [m for m in metrics if start_time <= m["timestamp"] <= end_time]
        
        if tags:
            metrics = [
                m for m in metrics
                if all(m["tags"].get(k) == v for k, v in tags.items())
            ]
        
        # Group by interval
        time_series = []
        current_time = start_time
        
        while current_time <= end_time:
            next_time = current_time + timedelta(seconds=interval_seconds)
            
            # Get metrics in this interval
            interval_metrics = [
                m for m in metrics
                if current_time <= m["timestamp"] < next_time
            ]
            
            if interval_metrics:
                values = [m["value"] for m in interval_metrics]
                time_series.append({
                    "timestamp": current_time.isoformat(),
                    "count": len(values),
                    "avg": sum(values) / len(values),
                    "min": min(values),
                    "max": max(values)
                })
            
            current_time = next_time
        
        return time_series
    
    def _parse_interval(self, interval: str) -> int:
        """Parse interval string to seconds"""
        unit = interval[-1]
        value = int(interval[:-1])
        
        if unit == 's':
            return value
        elif unit == 'm':
            return value * 60
        elif unit == 'h':
            return value * 3600
        elif unit == 'd':
            return value * 86400
        
        return 3600  # Default 1 hour
    
    def get_top_values(
        self,
        metric_name: str,
        tag_key: str,
        limit: int = 10,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None
    ) -> List[Dict[str, Any]]:
        """
        Get top values for a metric grouped by tag
        
        Args:
            metric_name: Name of the metric
            tag_key: Tag key to group by
            limit: Maximum number of results
            start_time: Start of time range
            end_time: End of time range
            
        Returns:
            List of top values with their tags
        """
        if metric_name not in self.metrics:
            return []
        
        # Get filtered metrics
        metrics = self.metrics[metric_name]
        
        if start_time:
            metrics = [m for m in metrics if m["timestamp"] >= start_time]
        
        if end_time:
            metrics = [m for m in metrics if m["timestamp"] <= end_time]
        
        # Group by tag value
        grouped: Dict[str, List[float]] = defaultdict(list)
        
        for metric in metrics:
            tag_value = metric["tags"].get(tag_key, "unknown")
            grouped[tag_value].append(metric["value"])
        
        # Calculate totals and sort
        results = [
            {
                "tag_value": tag_value,
                "count": len(values),
                "total": sum(values),
                "avg": sum(values) / len(values)
            }
            for tag_value, values in grouped.items()
        ]
        
        results.sort(key=lambda x: x["total"], reverse=True)
        
        return results[:limit]


# Global metrics aggregator instance
metrics_aggregator = MetricsAggregator()


async def aggregate_metrics(
    metric_name: str,
    start_time: Optional[datetime] = None,
    end_time: Optional[datetime] = None
) -> Dict[str, Any]:
    """
    Convenience function to get metric statistics
    
    Args:
        metric_name: Name of the metric
        start_time: Start of time range
        end_time: End of time range
        
    Returns:
        Metric statistics
    """
    return metrics_aggregator.get_metric_stats(metric_name, start_time, end_time)
