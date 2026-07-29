from fastapi import APIRouter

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
from app.api.incident_notes import router as notes_router
from app.api.playbook import router as playbook_router
from app.api.evidence import router as evidence_router
from app.api.autonomous import router as autonomous_router

api_router = APIRouter()

api_router.include_router(alerts_router)
api_router.include_router(collectors_router)
api_router.include_router(dashboard_router)
api_router.include_router(incidents_router)
api_router.include_router(investigation_router)
api_router.include_router(threat_router)
api_router.include_router(timeline_router)
api_router.include_router(websocket_router)
api_router.include_router(simulate_router)
api_router.include_router(copilot_router)
api_router.include_router(notes_router)
api_router.include_router(playbook_router)
api_router.include_router(evidence_router)
api_router.include_router(autonomous_router)