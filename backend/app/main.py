from fastapi import FastAPI

# Database
from app.db.database import Base, engine

# Import all models so SQLAlchemy registers them
import app.models

# Routers
from app.api.alerts import router as alerts_router
from app.api.collectors import router as collectors_router

from app.api.incidents import router as incidents_router
from app.api.investigation import router as investigation_router
from app.api.dashboard import router as dashboard_router

from fastapi.middleware.cors import CORSMiddleware
from app.api.threat_intel import router as threat_router
from app.api.timeline import router as timeline_router
from app.api.websocket import router as websocket_router
from app.api.simulate import router as simulate_router
from app.api.copilot import router as copilot_router
from app.api.timeline import router as timeline_router

# Create database tables (TEMPORARY for development)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SOCPilot",
    description="AI-Powered Security Operations Center (SOC) Assistant",
    version="0.1.0",
)

# Register API routers
app.include_router(alerts_router)
app.include_router(collectors_router)
app.include_router(incidents_router)
app.include_router(investigation_router)
app.include_router(dashboard_router)
app.include_router(threat_router)
app.include_router(timeline_router)
app.include_router(websocket_router)
app.include_router(simulate_router)
app.include_router(copilot_router)
app.include_router(timeline_router)



@app.get("/", tags=["Health"])
def root():
    return {
        "status": "online",
        "application": "SOCPilot",
        "version": "0.1.0",
        "message": "🚀 SOCPilot API is running successfully!"
    }


@app.get("/health", tags=["Health"])
def health():
    return {
        "status": "healthy"
    }

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)