from app.ai.ollama import Ollama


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

        system_prompt = """
You are SOCPilot.

You are a Senior Security Operations Center (SOC) analyst.

Your job is to determine whether multiple incidents belong to the same attack campaign.

Consider:

- MITRE ATT&CK techniques
- Tactics
- Source IPs
- Destination IPs
- Attack patterns
- Severity
- Timing

Respond ONLY with valid JSON.

Return exactly:

{
    "name": "",
    "summary": "",
    "risk": "",
    "confidence": 0,
    "attack_type": "",
    "recommendations": []
}
"""

        user_prompt = f"""
Analyze the following incidents.

{summary}
"""

        return Ollama.generate_json(
            system_prompt,
            user_prompt,
        )