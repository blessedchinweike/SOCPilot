from collections import defaultdict

from app.models.alert import Alert

from app.schemas.incident import Incident

from app.correlation.time_rules import within_time_window
from app.correlation.rules import (
    same_source_ip,
    same_agent,
    same_rule,
)

from app.correlation.attack_mapper import get_attack_title
from app.mitre.mapper import get_mitre_details


def correlate(
    alerts: list[Alert],
) -> list[Incident]:

    grouped = defaultdict(list)

    for alert in alerts:

        key = (

            alert.source_ip

            or alert.agent

            or alert.hostname

            or alert.username

            or "unknown"

        )

        grouped[key].append(alert)

    incidents = []

    incident_id = 1

    print(f"[Correlation] Groups: {len(grouped)}")

    for key, ip_alerts in grouped.items():

        alert_count = len(ip_alerts)

        if alert_count < 1:
            continue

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

        confidence = min(confidence, 100)

        if confidence >= 90:
            severity = "Critical"

        elif confidence >= 75:
            severity = "High"

        elif confidence >= 60:
            severity = "Medium"

        else:
            severity = "Low"

        technique = (
            ip_alerts[0].mitre_technique
            or "Unknown"
        )

        mitre = get_mitre_details(
            technique
        )

        incidents.append(

            Incident(

                incident_id=incident_id,

                title=get_attack_title(
                    ip_alerts[0].rule_id
                ),

                description=(
                    f"{alert_count} correlated alerts"
                ),

                severity=severity,

                confidence=confidence,

                status="Open",

                source_ip=getattr(
                    ip_alerts[0],
                    "source_ip",
                    None,
                ),

                destination_ip=getattr(
                    ip_alerts[0],
                    "destination_ip",
                    None,
                ),

                alerts=alert_count,

                first_seen=min(
                    a.timestamp
                    for a in ip_alerts
                ),

                last_seen=max(
                    a.timestamp
                    for a in ip_alerts
                ),

                mitre_technique=technique,

                mitre_name=mitre["name"],

                mitre_tactic=mitre["tactic"],

            )

        )

        incident_id += 1

    print(
        f"[Correlation] Generated: {len(incidents)}"
    )

    return incidents