import asyncio
import app.models
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.tasks.correlation_task import (
    correlation_loop,
)
from app.tasks.investigation_task import (
    investigation_loop,
)
from app.api.attack_graph import router as attack_graph_router
# ==============================
# Database
# ==============================

from app.db.database import Base, engine
import app.models  # Register SQLAlchemy models

# ==============================
# Background Tasks
# ==============================

from app.tasks.collector_task import collector_loop

# ==============================
# API Routers
# ==============================

from app.api.alerts import router as alerts_router
from app.api.collectors import router as collectors_router
from app.api.dashboard import router as dashboard_router
from app.api.incidents import router as incidents_router
from app.api.investigation import router as investigation_router
from app.api.threat_intel import router as threat_router
from app.api.timeline import router as timeline_router
from app.api.websocket import router as websocket_router
from app.api.simulate import router as simulate_router
from app.api.copilot import router as copilot_router
from app.api.incident_notes import router as incident_notes_router
from app.api.playbook import router as playbook_router
from app.api.evidence import router as evidence_router
from app.api.autonomous import router as autonomous_router
from app.api.response import router as response_router
from app.api.approval import router as approval_router
from app.api.report import router as report_router
from app.api.metrics import router as metrics_router
from app.api.analysis import router as analysis_router

# ==============================
# Database Initialization
# ==============================
print("=" * 80)
print("DATABASE:", engine.url)
print("REGISTERED TABLES:")
print(list(Base.metadata.tables.keys()))
print("=" * 80)
Base.metadata.create_all(bind=engine)

# ==============================
# FastAPI Application
# ==============================

app = FastAPI(
    title="SOCPilot",
    description="AI-Powered Security Operations Center (SOC) Assistant",
    version="1.0.0",
)

# ==============================
# Middleware
# ==============================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==============================
# Startup Events
# ==============================

@app.on_event("startup")
async def startup_event():
    """
    Start background workers.
    """
    asyncio.create_task(collector_loop())
    asyncio.create_task(correlation_loop())
    asyncio.create_task(investigation_loop())
# ==============================
# Health Endpoints
# ==============================

@app.get("/", tags=["Health"])
async def root():
    return {
        "status": "online",
        "application": "SOCPilot",
        "version": "1.0.0",
        "message": "🚀 SOCPilot API is running successfully!",
    }


@app.get("/health", tags=["Health"])
async def health():
    return {
        "status": "healthy",
    }

# ==============================
# API Registration
# ==============================

app.include_router(alerts_router)
app.include_router(collectors_router)
app.include_router(dashboard_router)
app.include_router(incidents_router)
app.include_router(investigation_router)
app.include_router(threat_router)
app.include_router(timeline_router)
app.include_router(websocket_router)
app.include_router(simulate_router)
app.include_router(copilot_router)
app.include_router(incident_notes_router)
app.include_router(playbook_router)
app.include_router(evidence_router)
app.include_router(autonomous_router)
app.include_router(attack_graph_router)
app.include_router(response_router)
app.include_router(approval_router)
app.include_router(report_router)
app.include_router(metrics_router)
app.include_router(analysis_router)