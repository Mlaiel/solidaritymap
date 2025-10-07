"""
MedCare-AI Main Application
Télémédecine & Diagnostic IA
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from config import settings

# Import routes
from api.routes import symptoms, consultations, prescriptions, image_analysis

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="Télémédecine & Diagnostic IA - Module MedCare",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "app": settings.APP_NAME,
        "version": settings.VERSION,
        "status": "operational",
        "description": "Télémédecine & Diagnostic IA",
        "endpoints": {
            "docs": "/docs",
            "health": "/health",
            "symptoms": f"{settings.API_PREFIX}/symptoms",
            "consultations": f"{settings.API_PREFIX}/consultations",
            "prescriptions": f"{settings.API_PREFIX}/prescriptions",
            "image_analysis": f"{settings.API_PREFIX}/image"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": settings.APP_NAME
    }


# Include routers
app.include_router(symptoms.router, prefix=settings.API_PREFIX, tags=["Symptoms"])
app.include_router(consultations.router, prefix=settings.API_PREFIX, tags=["Consultations"])
app.include_router(prescriptions.router, prefix=settings.API_PREFIX, tags=["Prescriptions"])
app.include_router(image_analysis.router, prefix=settings.API_PREFIX, tags=["Image Analysis"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8004,
        reload=settings.DEBUG
    )
