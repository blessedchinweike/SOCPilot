from pydantic import BaseModel


class ThreatIntel(BaseModel):
    ip: str
    country: str
    city: str
    organization: str
    asn: str

    reputation: str
    abuse_score: int

    vpn: bool
    tor: bool
    blacklisted: bool

    open_ports: list[int]