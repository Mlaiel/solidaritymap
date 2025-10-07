"""CORS middleware configuration"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
import logging

logger = logging.getLogger(__name__)


def setup_cors(app: FastAPI) -> None:
    """
    Setup CORS middleware for the application
    
    Args:
        app: FastAPI application instance
    """
    # Get allowed origins from environment
    origins_str = os.getenv(
        "CORS_ORIGINS",
        "http://localhost:3000,http://localhost:5173,https://ia2good.com"
    )
    
    origins = [origin.strip() for origin in origins_str.split(",")]
    
    logger.info(f"Configuring CORS with origins: {origins}")
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=["*"],
        max_age=600,  # Cache preflight requests for 10 minutes
    )
