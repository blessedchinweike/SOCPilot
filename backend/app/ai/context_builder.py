from typing import Any


class ContextBuilder:

    @staticmethod
    def build(incident) -> dict[str, Any]:
        """
        Build the complete context supplied to the LLM.

        Every AI feature uses this context.
        """

        return {
            "incident_id": incident.incident_id,
            "title": incident.title,
            "severity": incident.severity,
            "status": incident.status,
            "confidence": incident.confidence,
            "source_ip": incident.source_ip,
            "destination_ip": incident.destination_ip,
            "mitre_technique": incident.mitre_technique,
            "alerts": incident.alerts,
            "summary": incident.summary,
            "first_seen": incident.first_seen,
            "last_seen": incident.last_seen,
        }

    @staticmethod
    def to_markdown(context: dict) -> str:

        return f"""
Incident ID: {context['incident_id']}

Title: {context['title']}

Severity: {context['severity']}

Status: {context['status']}

Confidence: {context['confidence']}%

Source IP: {context['source_ip']}

Destination IP: {context['destination_ip']}

MITRE Technique: {context['mitre_technique']}

Number of Alerts: {context['alerts']}

Summary:
{context['summary']}

First Seen:
{context['first_seen']}

Last Seen:
{context['last_seen']}
"""