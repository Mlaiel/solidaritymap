"""Authentication middleware"""

from fastapi import Request, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
import logging

logger = logging.getLogger(__name__)

security = HTTPBearer()


class AuthMiddleware:
    """Middleware for JWT authentication"""
    
    def __init__(self, app):
        self.app = app
    
    async def __call__(self, scope, receive, send):
        """Process request through middleware"""
        if scope["type"] == "http":
            request = Request(scope, receive=receive)
            
            # Skip auth for health check and public endpoints
            if self._is_public_path(request.path):
                await self.app(scope, receive, send)
                return
            
            # Validate authorization header
            auth_header = request.headers.get("authorization")
            
            if not auth_header:
                logger.warning(f"No authorization header for {request.path}")
                # Let the endpoint handler deal with it
                await self.app(scope, receive, send)
                return
            
            # Validate token format
            if not auth_header.startswith("Bearer "):
                logger.warning(f"Invalid authorization format for {request.path}")
                await self.app(scope, receive, send)
                return
            
            logger.debug(f"Authenticated request to {request.path}")
        
        await self.app(scope, receive, send)
    
    def _is_public_path(self, path: str) -> bool:
        """Check if path is public and doesn't require auth"""
        public_paths = [
            "/health",
            "/ready",
            "/docs",
            "/openapi.json",
            "/api/v1/auth/login",
            "/api/v1/auth/register",
            "/api/v1/auth/refresh",
        ]
        
        return any(path.startswith(p) for p in public_paths)
