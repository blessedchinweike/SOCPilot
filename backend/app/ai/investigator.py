from app.schemas.incident import Incident


def investigate(incident: Incident) -> dict:
    """
    Generates an AI investigation report for a correlated incident.
    """

    if incident.severity.lower() == "critical":
        risk = "Critical"
        confidence = 96

    elif incident.severity.lower() == "high":
        risk = "High"
        confidence = 91

    elif incident.severity.lower() == "medium":
        risk = "Medium"
        confidence = 82

    else:
        risk = "Low"
        confidence = 70

    summary = (
        f"SOCPilot correlated {incident.alerts} security alerts "
        f"originating from {incident.source_ip}. "
        f"The observed activity matches the behaviour of "
        f"{incident.title.lower()} and has been grouped into "
        f"a single security incident."
    )

    impact = (
        "If left unresolved, this activity could allow an attacker "
        "to gain unauthorized access, compromise sensitive data, "
        "or establish persistence within the environment."
    )

    recommendations = [
        "Immediately investigate the source IP.",
        "Review authentication and system logs.",
        "Block or isolate the affected host if necessary.",
        "Verify user account activity.",
        "Search for related indicators across the environment.",
        "Continue monitoring for repeated activity.",
    ]

    return {
        "incident": incident,
        "risk": risk,
        "confidence": confidence,
        "summary": summary,
        "impact": impact,
        "recommendations": recommendations,
    }