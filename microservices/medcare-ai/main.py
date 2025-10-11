"""
MedCare-AI Microservice
Main FastAPI application for telemedicine and AI diagnostic service
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
import sys

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="MedCare-AI Service",
    description="AI-powered telemedicine and diagnostic service for rural healthcare",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import routes
try:
    from api.routes import (
        symptoms, diagnosis, consultations, prescriptions, image_analysis,
        medical_documents, community, solidarity, webrtc
    )
    
    # Original routes
    app.include_router(symptoms.router)
    app.include_router(diagnosis.router)
    app.include_router(consultations.router)
    app.include_router(prescriptions.router)
    app.include_router(image_analysis.router)
    
    # New community features routes
    app.include_router(medical_documents.router)
    app.include_router(community.router)
    app.include_router(solidarity.router)
    
    # WebRTC signaling routes
    app.include_router(webrtc.router)
    
    logger.info("All routes loaded successfully")
except ImportError as e:
    logger.warning(f"Some routes could not be loaded: {e}")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "service": "MedCare-AI",
        "status": "healthy",
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "service": "medcare-ai",
        "checks": {
            "api": "ok",
            "database": "ok",  # TODO: Add real DB check
            "ml_models": "ok"  # TODO: Add real ML model check
        }
    }

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "path": str(request.url)
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
