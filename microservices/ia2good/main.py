"""FastAPI application for IA2GOOD module"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from config import settings
from api.routes import cases, volunteers, matching, assignments, geolocation, analytics, auth, issues, events, campaigns, media, chat

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Humanitarian Case Management & Volunteer Matching Platform",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# CORS middleware - Allow all origins in development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=False,  # Must be False when allow_origins=["*"]
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": f"Welcome to {settings.APP_NAME} API",
        "version": settings.APP_VERSION,
        "docs": "/api/docs"
    }


# Include routers
app.include_router(auth.router, prefix="/api/v1/ia2good", tags=["Authentication"])
app.include_router(cases.router, prefix="/api/v1/ia2good", tags=["Cases"])
app.include_router(volunteers.router, prefix="/api/v1/ia2good", tags=["Volunteers"])
app.include_router(matching.router, prefix="/api/v1/ia2good", tags=["Matching"])
app.include_router(assignments.router, prefix="/api/v1/ia2good", tags=["Assignments"])
app.include_router(geolocation.router, prefix="/api/v1/ia2good", tags=["Geolocation"])
app.include_router(analytics.router, prefix="/api/v1/ia2good", tags=["Analytics"])
# Civic engagement modules
app.include_router(issues.router, prefix="/api/v1/ia2good", tags=["Issues"])
app.include_router(events.router, prefix="/api/v1/ia2good", tags=["Events"])
app.include_router(campaigns.router, prefix="/api/v1/ia2good", tags=["Campaigns"])
# Real-time communication
app.include_router(chat.router, prefix="/api/v1/ia2good", tags=["Chat"])
# Media and streaming
app.include_router(media.router, prefix="/api/v1/ia2good", tags=["Media"])


# Exception handlers
@app.exception_handler(404)
async def not_found_handler(request, exc):
    """Handle 404 errors"""
    return JSONResponse(
        status_code=404,
        content={"detail": "Resource not found"}
    )


@app.exception_handler(500)
async def internal_error_handler(request, exc):
    """Handle 500 errors"""
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
