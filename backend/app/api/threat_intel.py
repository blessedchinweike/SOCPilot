from fastapi import APIRouter

from app.services.threat_intel import ThreatIntelService

router = APIRouter(
    prefix="/threat-intel",
    tags=["Threat Intelligence"],
)


@router.get("/{ip}")
def threat_lookup(ip: str):

    return ThreatIntelService.lookup(ip)