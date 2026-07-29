from app.ai.provider import AIProvider


class CampaignAI:

    @staticmethod
    def analyze(incidents):

        summary = "\n".join(
            [
                f"""
Incident:
{incident.title}

Severity:
{incident.severity}

MITRE Technique:
{incident.mitre_technique}

MITRE Name:
{incident.mitre_name}

MITRE Tactic:
{incident.mitre_tactic}

Source IP:
{incident.source_ip}

Destination IP:
{incident.destination_ip}
"""
                for incident in incidents
            ]
        )

        prompt = f"""
You are a Tier-3 SOC Analyst.

Analyze these incidents and determine whether they belong to one cyber attack campaign.

{summary}

Return ONLY JSON.

{{
    "name":"",
    "summary":"",
    "risk":"",
    "confidence":95,
    "attack_type":"",
    "recommendations":[]
}}
"""

        return AIProvider.generate_json(prompt)