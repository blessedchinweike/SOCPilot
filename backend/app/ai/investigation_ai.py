from app.ai.provider import AIProvider
from app.ai.explain import ExplainableAI

class InvestigationAI:

    @staticmethod
    def investigate(
        incident,
        threat_intel,
        history,
    ):

        if history:

            history_text = "\n".join(
                [
                    f"- {item.created_at} | "
                    f"Source IP: {item.source_ip} | "
                    f"Host: {item.hostname or 'Unknown'} | "
                    f"User: {item.username or 'Unknown'} | "
                    f"Technique: {item.mitre_technique}"
                    for item in history
                ]
            )

        else:

            history_text = "No previous incidents recorded."

        prompt = f"""
You are SOCPilot, an expert Tier-3 SOC Analyst.

Your task is to perform a professional incident investigation.

=========================
CURRENT INCIDENT
=========================

Title:
{incident.title}

Severity:
{incident.severity}

Status:
{incident.status}

Confidence:
{incident.confidence}

Source IP:
{incident.source_ip}

Destination IP:
{getattr(incident, "destination_ip", "Unknown")}

MITRE Technique:
{incident.mitre_technique}

MITRE Name:
{incident.mitre_name}

MITRE Tactic:
{incident.mitre_tactic}

=========================
THREAT INTELLIGENCE
=========================

Country:
{threat_intel.country}

City:
{threat_intel.city}

Organization:
{threat_intel.organization}

ASN:
{threat_intel.asn}

Reputation:
{threat_intel.reputation}

Abuse Score:
{threat_intel.abuse_score}

VPN:
{threat_intel.vpn}

TOR:
{threat_intel.tor}

Blacklisted:
{threat_intel.blacklisted}

Open Ports:
{", ".join(map(str, threat_intel.open_ports)) if threat_intel.open_ports else "None"}

=========================
PREVIOUS INCIDENT HISTORY
=========================

{history_text}

=========================
OBJECTIVES
=========================

Analyze the incident.

Determine:

1. Risk Level
2. Confidence
3. Executive Summary
4. Business Impact
5. Root Cause
6. MITRE ATT&CK Analysis
7. Whether this appears to be part of an ongoing campaign based on previous incidents.
8. Recommended containment actions.
9. Recommended eradication actions.
10. Recommended recovery actions.

Respond ONLY with valid JSON.

{{
    "risk": "Critical",
    "confidence": 96,
    "summary": "...",
    "impact": "...",
    "root_cause": "...",
    "campaign_detected": true,
    "campaign_reason": "...",
    "mitre_analysis": "...",
    "recommendations": [
        "...",
        "...",
        "..."
    ]
}}
"""

        ai_response = AIProvider.generate_json(prompt)
        return ExplainableAI.explain(incident, ai_response)