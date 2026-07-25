from app.models.alert import Alert


def same_source_ip(alerts: list[Alert]) -> bool:
    """
    Returns True if all alerts have the same source IP.
    """
    ips = {alert.source_ip for alert in alerts if alert.source_ip}
    return len(ips) == 1


def same_agent(alerts: list[Alert]) -> bool:
    """
    Returns True if all alerts originated from the same agent.
    """
    agents = {alert.agent_name for alert in alerts}
    return len(agents) == 1


def same_rule(alerts: list[Alert]) -> bool:
    """
    Returns True if all alerts share the same Wazuh rule ID.
    """
    rules = {alert.rule_id for alert in alerts}
    return len(rules) == 1