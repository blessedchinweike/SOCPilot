ATTACK_TYPES = {
    "5710": "Possible SSH Brute Force",
    "5715": "Successful SSH Login",
    "31533": "SQL Injection Attempt",
    "31103": "Cross-Site Scripting Attempt",
    "5501": "Malware Detection",
    "554": "Authentication Failure",
}


def get_attack_title(rule_id: str) -> str:
    """
    Returns a human-readable incident title
    based on the Wazuh rule ID.
    """

    return ATTACK_TYPES.get(rule_id, "Unknown Security Incident")