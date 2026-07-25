from app.types.threat_intel import ThreatIntel


def lookup_ip(ip: str) -> ThreatIntel:
    """
    Temporary Threat Intelligence Service.

    Later this function will query:

    • AbuseIPDB
    • VirusTotal
    • IPInfo
    • Shodan

    """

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