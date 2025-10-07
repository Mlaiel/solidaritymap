"""
Guardian-Agent Main Application
FastAPI application for Guardian accessibility module
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from config import settings
from api.routes import sos, hazards, communication

# Configure logging
logging.basicConfig(
    level=logging.INFO if not settings.DEBUG else logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
    Guardian-Agent: Module d'accessibilité et de protection pour personnes sourdes/malentendantes
    
    ## Fonctionnalités
    
    * **SOS d'urgence**: Système d'alerte avec countdown et dispatch automatique
    * **Détection dangers**: Analyse audio en temps réel (IA) pour détecter véhicules, sirènes, alarmes, etc.
    * **Communication assistée**: Speech-to-Text, Text-to-Speech, traduction
    * **Interface accessible**: 100% WCAG AA compliant avec alertes visuelles et haptiques
    
    ## Modules
    
    * **SOS**: `/guardian/sos/*` - Système d'alerte d'urgence
    * **Hazards**: `/guardian/hazards/*` - Détection de dangers audio
    * **Communication**: `/guardian/communication/*` - Outils de communication
    """,
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO: Configure properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(sos.router)
app.include_router(hazards.router)
app.include_router(communication.router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "online",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


@app.on_event("startup")
async def startup_event():
    """Startup event handler"""
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    logger.info("Guardian-Agent microservice is ready")
    # TODO: Initialize ML models
    # TODO: Connect to database
    # TODO: Initialize background tasks


@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event handler"""
    logger.info("Shutting down Guardian-Agent microservice")
    # TODO: Cleanup resources
    # TODO: Close database connections


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8001,
        reload=settings.DEBUG
    )
