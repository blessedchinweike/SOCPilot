import json


class PromptBuilder:

    @staticmethod
    def build(context):

        incident = context["incident"]

        previous_incidents = context.get(
            "previous_incidents",
            [],
        )

        system = """
You are SOCPilot.

You are an expert Tier-3 SOC Analyst.

Your job is to investigate cybersecurity incidents using:

- the current incident
- historical incidents
- MITRE ATT&CK knowledge
- attack progression
- IOC correlation

Always return ONLY valid JSON.

Do NOT return markdown.

Return exactly this schema:

{
    "executive_summary":"",
    "technical_summary":"",
    "root_cause":"",
    "attack_story":"",
    "attack_chain":[],
    "mitre_analysis":[],
    "ioc_summary":[],
    "affected_assets":[],
    "business_impact":"",
    "severity":"",
    "confidence":95,
    "recommendations":[],
    "containment":[],
    "eradication":[],
    "recovery":[],
    "lessons_learned":""
}
"""

        user = f"""
CURRENT INCIDENT

Title:
{incident.title}

Description:
{incident.description}

Severity:
{incident.severity}

Confidence:
{incident.confidence}

Source IP:
{incident.source_ip}

Destination IP:
{incident.destination_ip}

MITRE Technique:
{incident.mitre_technique}

MITRE Name:
{incident.mitre_name}

MITRE Tactic:
{incident.mitre_tactic}

---------------------------------------

SIMILAR HISTORICAL INCIDENTS

{json.dumps(previous_incidents, indent=2)}

---------------------------------------

Use the historical incidents to improve your reasoning where applicable.
"""

        return {
            "system": system,
            "user": user,
        }