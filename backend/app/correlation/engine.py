from collections import defaultdict
from app.correlation.time_rules import within_time_window
from app.models.alert import Alert
from app.schemas.incident import Incident
from app.correlation.attack_mapper import get_attack_title
from app.correlation.rules import (
    same_source_ip,
    same_agent,
    same_rule,
)
from app.mitre.mapper import get_mitre_details

def correlate(alerts: list[Alert]) -> list[Incident]:
    """
    Correlate alerts and generate potential incidents.
    """

    # Group alerts by source IP
    grouped = defaultdict(list)

    for alert in alerts:
        if alert.source_ip:
            grouped[alert.source_ip].append(alert)

    incidents: list[Incident] = []
    incident_id = 1

    # Analyze each group
    for ip, ip_alerts in grouped.items():

        alert_count = len(ip_alerts)

        # Ignore groups with fewer than 1 alert
        if alert_count < 1:
            continue

        # -----------------------------
        # Confidence Score Calculation
        # -----------------------------
        confidence = 40

        if same_source_ip(ip_alerts):
            confidence += 20

        if same_agent(ip_alerts):
            confidence += 15

        if same_rule(ip_alerts):
            confidence += 15

        if within_time_window(ip_alerts):
            confidence += 20

        if alert_count >= 10:
            confidence += 10

        # Ensure confidence never exceeds 100
        confidence = min(confidence, 100)

        # -----------------------------
        # Severity Calculation
        # -----------------------------
        if confidence >= 90:
            severity = "Critical"
        elif confidence >= 75:
            severity = "High"
        elif confidence >= 60:
            severity = "Medium"
        else:
            severity = "Low"

        technique = ip_alerts[0].mitre_technique or "Unknown"

        mitre = get_mitre_details(technique)

        # -----------------------------
        # Create Incident
        # -----------------------------
        incidents.append(
           Incident(
                incident_id=incident_id,
                title=get_attack_title(ip_alerts[0].rule_id),
                severity=severity,
                confidence=confidence,
                status="Open",
                source_ip=ip,
                alerts=alert_count,

                mitre_technique=technique,
                mitre_name=mitre["name"],
                mitre_tactic=mitre["tactic"],
)
)
        incident_id += 1

    return incidents