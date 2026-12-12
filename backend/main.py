import os
from contextlib import asynccontextmanager
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

BASE = Path(__file__).resolve().parents[1]
load_dotenv(BASE / ".env")

from backend.database import init_db
from backend.routes.auth import router as auth_router
from backend.routes.prediction import router as prediction_router

MODEL_PATH = BASE / "ml/models/logisticregression_baseline.joblib"

frontend_origins = [
    origin.strip()
    for origin in os.getenv(
        "FRONTEND_URL",
        "http://localhost:5173,http://127.0.0.1:5173",
    ).split(",")
    if origin.strip()
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="FireCast Sentinel API",
    description="Experimental next-day forest fire risk assessment API",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=frontend_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(prediction_router)
app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "project": "FireCast Sentinel",
        "status": "running",
        "docs": "/docs",
    }


@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "model_available": MODEL_PATH.exists(),
        "model": "Logistic Regression baseline",
        "prediction_type": "experimental_uncalibrated_score",
    }
