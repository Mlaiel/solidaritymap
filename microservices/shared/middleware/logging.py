"""Logging middleware for request/response tracking"""

from fastapi import Request
import time
import logging
import json
from typing import Callable
from uuid import uuid4

logger = logging.getLogger(__name__)


class LoggingMiddleware:
    """Middleware for logging HTTP requests and responses"""
    
    def __init__(self, app):
        self.app = app
    
    async def __call__(self, scope, receive, send):
        """Process request through logging middleware"""
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        
        # Generate request ID
        request_id = str(uuid4())
        
        # Create request object
        request = Request(scope, receive=receive)
        
        # Log request
        start_time = time.time()
        
        logger.info(
            json.dumps({
                "event": "request_started",
                "request_id": request_id,
                "method": request.method,
                "path": request.url.path,
                "query": str(request.url.query),
                "client_ip": request.client.host if request.client else None,
                "user_agent": request.headers.get("user-agent"),
            })
        )
        
        # Add request ID to scope
        scope["request_id"] = request_id
        
        # Process request and capture response
        async def send_wrapper(message):
            """Wrap send to capture response status"""
            if message["type"] == "http.response.start":
                # Calculate duration
                duration = time.time() - start_time
                
                # Log response
                logger.info(
                    json.dumps({
                        "event": "request_completed",
                        "request_id": request_id,
                        "method": request.method,
                        "path": request.url.path,
                        "status_code": message["status"],
                        "duration_ms": round(duration * 1000, 2),
                    })
                )
            
            await send(message)
        
        await self.app(scope, receive, send_wrapper)


def setup_logging():
    """Configure logging for the application"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
        ]
    )
    
    # Set specific log levels
    logging.getLogger("uvicorn").setLevel(logging.INFO)
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
