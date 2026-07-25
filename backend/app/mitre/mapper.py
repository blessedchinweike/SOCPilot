MITRE_MAP = {
    "T1110": {
        "name": "Brute Force",
        "tactic": "Credential Access",
    },
    "T1059": {
        "name": "Command and Scripting Interpreter",
        "tactic": "Execution",
    },
    "T1190": {
        "name": "Exploit Public-Facing Application",
        "tactic": "Initial Access",
    },
    "T1055": {
        "name": "Process Injection",
        "tactic": "Defense Evasion",
    },
    "T1078": {
        "name": "Valid Accounts",
        "tactic": "Persistence",
    },
}


def get_mitre_details(technique_id: str) -> dict:
    """
    Returns MITRE ATT&CK information for a technique.
    """

    return MITRE_MAP.get(
        technique_id,
        {
            "name": "Unknown",
            "tactic": "Unknown",
        },
    )