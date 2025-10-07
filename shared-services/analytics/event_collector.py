"""Event collector for analytics"""

import os
from typing import Dict, Any, Optional
from datetime import datetime
import logging
import json

logger = logging.getLogger(__name__)

# Analytics configuration
ANALYTICS_ENABLED = os.getenv("ANALYTICS_ENABLED", "true").lower() == "true"


class EventCollector:
    """Collect and store analytics events"""
    
    def __init__(self):
        """Initialize event collector"""
        self.enabled = ANALYTICS_ENABLED
        self.events_buffer = []
        self.buffer_size = 100
    
    async def track_event(
        self,
        event_type: str,
        user_id: Optional[str] = None,
        module: Optional[str] = None,
        properties: Optional[Dict[str, Any]] = None,
        timestamp: Optional[datetime] = None
    ) -> bool:
        """
        Track an analytics event
        
        Args:
            event_type: Type of event (e.g., 'case_created', 'user_login')
            user_id: User ID associated with event
            module: Module name (ia2good, guardian, etc.)
            properties: Additional event properties
            timestamp: Event timestamp (defaults to now)
            
        Returns:
            True if event was tracked successfully
        """
        if not self.enabled:
            return False
        
        event = {
            "event_type": event_type,
            "user_id": user_id,
            "module": module,
            "properties": properties or {},
            "timestamp": (timestamp or datetime.now()).isoformat()
        }
        
        # Add to buffer
        self.events_buffer.append(event)
        
        # Flush if buffer is full
        if len(self.events_buffer) >= self.buffer_size:
            await self.flush()
        
        logger.info(f"Tracked event: {event_type} (user: {user_id}, module: {module})")
        return True
    
    async def flush(self):
        """Flush events buffer to storage"""
        if not self.events_buffer:
            return
        
        # TODO: Send to analytics backend (e.g., PostgreSQL, ClickHouse, BigQuery)
        # In production, this would batch insert into database
        
        logger.info(f"Flushing {len(self.events_buffer)} events to storage")
        
        # For now, just log
        for event in self.events_buffer:
            logger.debug(f"Event: {json.dumps(event)}")
        
        self.events_buffer.clear()
    
    async def track_page_view(
        self,
        user_id: str,
        page_path: str,
        module: str,
        referrer: Optional[str] = None
    ):
        """Track page view event"""
        await self.track_event(
            event_type="page_view",
            user_id=user_id,
            module=module,
            properties={
                "page_path": page_path,
                "referrer": referrer
            }
        )
    
    async def track_action(
        self,
        user_id: str,
        action: str,
        module: str,
        target: Optional[str] = None,
        properties: Optional[Dict[str, Any]] = None
    ):
        """Track user action event"""
        props = properties or {}
        if target:
            props["target"] = target
        
        await self.track_event(
            event_type=f"action_{action}",
            user_id=user_id,
            module=module,
            properties=props
        )
    
    async def track_error(
        self,
        error_type: str,
        error_message: str,
        user_id: Optional[str] = None,
        module: Optional[str] = None,
        stack_trace: Optional[str] = None
    ):
        """Track error event"""
        await self.track_event(
            event_type="error",
            user_id=user_id,
            module=module,
            properties={
                "error_type": error_type,
                "error_message": error_message,
                "stack_trace": stack_trace
            }
        )
    
    async def track_performance(
        self,
        metric_name: str,
        value: float,
        module: str,
        user_id: Optional[str] = None,
        tags: Optional[Dict[str, str]] = None
    ):
        """Track performance metric"""
        await self.track_event(
            event_type="performance",
            user_id=user_id,
            module=module,
            properties={
                "metric_name": metric_name,
                "value": value,
                "tags": tags or {}
            }
        )


# Global event collector instance
event_collector = EventCollector()


async def track_event(
    event_type: str,
    user_id: Optional[str] = None,
    module: Optional[str] = None,
    properties: Optional[Dict[str, Any]] = None
) -> bool:
    """
    Convenience function to track event
    
    Args:
        event_type: Type of event
        user_id: User ID
        module: Module name
        properties: Event properties
        
    Returns:
        True if tracked successfully
    """
    return await event_collector.track_event(event_type, user_id, module, properties)
