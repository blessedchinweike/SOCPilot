from fastapi import APIRouter

from app.services.threat_intel import lookup_ip

router = APIRouter(
    prefix="/threat-intel",
    tags=["Threat Intelligence"],
)


@router.get("/{ip}")
def threat_lookup(ip: str):
    return lookup_ip(ip)