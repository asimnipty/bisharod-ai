from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    description=settings.description,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Next.js
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "platform": settings.app_name,
        "version": settings.version,
        "status": "online",
        "description": settings.description,
        "endpoints": {
            "health":        "/health",
            "chat":          "/chat          (Day 2)",
            "match_experts": "/match-experts (Week 2)",
            "stream":        "/stream-match  (Week 4)",
        }
    }

@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": settings.app_name,
        "version": settings.version,
        "ai_engine": "ollama (local)",
        "vector_db": "chromadb (pending)",
        "agent":     "langgraph (pending)",
    }