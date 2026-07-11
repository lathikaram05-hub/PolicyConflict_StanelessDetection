from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import (
    upload,
    analyze,
    chatbot,
    report,
    graph
)

app = FastAPI(
    title="AI Policy Guardian",
    description="AI-powered Enterprise Policy Intelligence Platform",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



app.include_router(
    upload.router,
    prefix="/api/upload",
    tags=["Upload"]
)

app.include_router(
    analyze.router,
    prefix="/api/analyze",
    tags=["Analysis"]
)

app.include_router(
    chatbot.router,
    prefix="/api/chat",
    tags=["Chatbot"]
)

app.include_router(
    report.router,
    prefix="/api/report",
    tags=["Reports"]
)

app.include_router(
    graph.router,
    prefix="/api/graph",
    tags=["Knowledge Graph"]
)


# -----------------------------
# Root Endpoint
# -----------------------------

@app.get("/")
def root():

    return {
        "project": "AI Policy Guardian",
        "version": "1.0.0",
        "status": "Running",
        "hackathon": "Societe Generale Global Solution Centre",
        "features": [
            "Policy Upload",
            "Conflict Detection",
            "Redundancy Detection",
            "Staleness Detection",
            "Knowledge Graph",
            "Compliance Mapping",
            "Policy Harmonization",
            "AI Chatbot"
        ]
    }


# -----------------------------
# Health Check
# -----------------------------

@app.get("/health")
def health():

    return {
        "status": "Healthy"
    }
from app.services.model_manager import model_manager
@app.on_event("startup")
async def startup_event():

    model_manager.warmup()