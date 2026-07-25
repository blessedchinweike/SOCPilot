from app.schemas.normalized_event import NormalizedEvent


def normalize_wazuh_alert(alert: dict) -> NormalizedEvent:
    mitre = None

    if "mitre" in alert["rule"]:
        ids = alert["rule"]["mitre"].get("id", [])
        if ids:
            mitre = ids[0]

    return NormalizedEvent(
        source="Wazuh",
        timestamp=alert["timestamp"],
        agent_name=alert["agent"]["name"],
        rule_id=alert["rule"]["id"],
        rule_level=alert["rule"]["level"],
        description=alert["rule"]["description"],
        source_ip=alert.get("srcip"),
        mitre_technique=mitre,
        raw_event=alert
    )