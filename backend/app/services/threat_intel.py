from app.types.threat_intel import ThreatIntel


class ThreatIntelService:

    @staticmethod
    def lookup(ip: str) -> ThreatIntel:

        return ThreatIntel(
            ip=ip,
            country="Nigeria",
            city="Abuja",
            organization="MTN Nigeria",
            asn="AS29465",
            reputation="Suspicious",
            abuse_score=84,
            vpn=False,
            tor=False,
            blacklisted=True,
            open_ports=[22, 80, 443],
        )


# Backward compatibility
def lookup_ip(ip: str) -> ThreatIntel:
    return ThreatIntelService.lookup(ip)