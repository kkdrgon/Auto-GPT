from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import auth, organizations, workflows
from app.core.config import settings
from app.db.session import init_db

app = FastAPI(title=settings.app_name, version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth.router)
app.include_router(organizations.router)
app.include_router(workflows.router)


@app.get("/health", tags=["system"])
def healthcheck() -> dict:
    return {"status": "ok", "environment": settings.environment}


@app.on_event("startup")
def startup_event() -> None:
    init_db()
