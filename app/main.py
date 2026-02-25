from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from loguru import logger
import sys
import uuid

from app.models.schemas import ChatRequest, ChatResponse
from app.agents.orchestrator_agent import OrchestratorAgent
from config.settings import settings

# Logging ayarları
logger.remove()
logger.add(
    sys.stdout,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {name}:{function}:{line} | {message}",
    level=settings.LOG_LEVEL
)
logger.add(
    "logs/aura_agent_{time:YYYY-MM-DD}.log",
    rotation="1 day",
    retention="30 days",
    level="INFO"
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Uygulama başlangıç ve bitiş işlemleri"""
    # Başlangıç
    logger.info("Aura AI Agent başlatılıyor...")
    app.state.orchestrator = OrchestratorAgent()
    logger.info("Aura AI Agent başarıyla başlatıldı")
    
    yield
    
    # Bitiş
    logger.info("Aura AI Agent kapatılıyor...")

# FastAPI uygulaması
app = FastAPI(
    title="Aura AI Agent",
    description="Akıllı Aura API Asistanı",
    version="1.0.0",
    lifespan=lifespan
)

# CORS ayarları
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Ana sayfa"""
    return {
        "service": "Aura AI Agent",
        "version": "1.0.0",
        "status": "active"
    }

@app.get("/health")
async def health_check():
    """Sağlık kontrolü"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, background_tasks: BackgroundTasks):
    """Chat endpoint'i"""
    
    try:
        # Session ID yoksa oluştur
        session_id = request.session_id or str(uuid.uuid4())
        
        # Orchestrator'ı çağır
        result = await app.state.orchestrator.process({
            "message": request.message,
            "session_id": session_id
        })
        
        # Logging background'da yap
        background_tasks.add_task(
            log_interaction,
            session_id,
            request.message,
            result
        )
        
        return ChatResponse(
            response=result["response"],
            intent=result["intent"],
            analysis=result.get("analysis"),
            session_id=session_id
        )
        
    except Exception as e:
        logger.error(f"Chat hatası: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    """Streaming chat endpoint'i"""
    # Streaming implementasyonu için
    pass

@app.delete("/chat/{session_id}")
async def clear_conversation(session_id: str):
    """Konuşma geçmişini temizle"""
    try:
        await app.state.orchestrator.memory.clear_conversation(session_id)
        return {"message": "Konuşma geçmişi temizlendi"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def log_interaction(session_id: str, message: str, result: Dict):
    """Etkileşimleri logla"""
    logger.info(f"Session: {session_id} | Message: {message} | Intent: {result['intent']}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )