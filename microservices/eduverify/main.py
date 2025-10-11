"""
EduVerify Main Application
FastAPI application for educational AI platform
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from config import settings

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
    EduVerify: Plateforme éducative IA interactive
    
    ## Fonctionnalités
    
    * **Content Processing**: Upload multi-format (PDF, vidéo, audio, URL)
    * **Quiz Generation**: Génération automatique avec IA (GPT-4, Claude, Gemini)
    * **Fact-Checking**: Vérification faits temps réel (>92% précision)
    * **100+ Langues**: Support multilingue avec détection dialectes
    * **Live Lecture**: Capture cours en direct (<3s latency)
    * **Explanations**: Explications professionnelles niveau universitaire
    * **Educational Chatroom**: Chat temps réel avec accessibilité intégrée
    
    ## Modules
    
    * **Content**: `/eduverify/content/*` - Gestion contenu éducatif
    * **Quizzes**: `/eduverify/quizzes/*` - Génération et gestion quiz
    * **Fact-Check**: `/eduverify/fact-check/*` - Vérification faits
    * **Explanations**: `/eduverify/explanations/*` - Explications professionnelles
    * **Analytics**: `/eduverify/analytics/*` - Statistiques apprentissage
    * **Chatroom**: `/eduverify/chatrooms/*` + WebSocket - Chat éducatif accessible
    
    ## Accessibilité ♿
    
    * **Pour Aveugles**: TTS, screen readers, audio descriptions
    * **Pour Sourds**: Captions automatiques, alertes visuelles, transcriptions temps réel
    * **Orchestrateur**: Service central d'accessibilité sur port 8003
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

# Include API routers
from api.routes import (
    content_router,
    quizzes_router,
    fact_checking_router,
    explanations_router,
    analytics_router,
    chatroom_router,
)

app.include_router(content_router)
app.include_router(quizzes_router)
app.include_router(fact_checking_router)
app.include_router(explanations_router)
app.include_router(analytics_router)
app.include_router(chatroom_router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "online",
        "docs": "/docs",
        "features": [
            "Multi-format content processing",
            "AI-powered quiz generation",
            "Real-time fact-checking",
            "100+ languages support",
            "Live lecture capture",
            "Professional explanations",
            "Educational chatroom with accessibility (TTS, captions, visual alerts)"
        ]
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
    
    # Initialize database - create all tables if not exist
    try:
        from database import init_db
        init_db()
        logger.info("✅ Database initialized successfully")
    except Exception as e:
        logger.error(f"❌ Database initialization failed: {e}")
        raise
    
    logger.info("EduVerify microservice is ready")
    logger.info(f"📚 Content upload: /eduverify/content/upload")
    logger.info(f"🎯 Quiz generation: /eduverify/quizzes/generate")
    logger.info(f"✓ Fact-checking: /eduverify/fact-check/verify")
    logger.info(f"💬 Chatroom WebSocket: ws://localhost:8002/ws/chatroom")


@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event handler"""
    logger.info("Shutting down EduVerify microservice")
    # Close database connections gracefully
    from database import engine
    engine.dispose()
    logger.info("✅ Database connections closed")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8002,
        reload=settings.DEBUG
    )
