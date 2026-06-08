from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.tasks import router as tasks_router
from app.core.config import settings

app = FastAPI(
    title="Angular + FastAPI + Firestore API",
    version="1.0.0",
    description="Backend FastAPI conectado a Firebase Firestore mediante Firebase Admin SDK.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks_router, prefix="/api", tags=["tasks"])


@app.get("/health")
def health_check():
    return {"status": "ok", "environment": settings.app_env}
