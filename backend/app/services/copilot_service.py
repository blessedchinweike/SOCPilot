import re

from sqlalchemy.orm import Session

from app.ai.ollama import Ollama

from app.models.incident import Incident
from app.models.incident_analysis import IncidentAnalysis

from app.services.conversation_service import ConversationService


class CopilotService:

    @staticmethod
    def chat(
        db: Session,
        prompt: str,
    ) -> str:

        incident = CopilotService._find_incident(
            db,
            prompt,
        )

        history = ConversationService.history(
            db=db,
            limit=10,
        )

        messages = [

            {
                "role": "system",
                "content": """
You are SOCPilot.

You are an expert Senior SOC Analyst.

Your responsibilities include:

• Incident Investigation
• Threat Hunting
• Malware Analysis
• IOC Analysis
• MITRE ATT&CK Mapping
• Digital Forensics
• Detection Engineering
• Incident Response

Rules:

- Be concise.
- Be technically accurate.
- Use markdown.
- Never invent information.
- If information is unavailable, clearly say so.
- If incident context is supplied, answer ONLY from that context.
""",
            }

        ]

        # Previous conversation
        for chat in history:

            messages.append(
                {
                    "role": chat.role,
                    "content": chat.message,
                }
            )

        # Incident context
        if incident:

            analysis = (
                db.query(IncidentAnalysis)
                .filter(
                    IncidentAnalysis.incident_id == incident.id
                )
                .first()
            )

            context = f"""
CURRENT INCIDENT

ID:
{incident.id}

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

Executive Summary:
{analysis.executive_summary if analysis else ""}

Technical Summary:
{analysis.technical_summary if analysis else ""}

Root Cause:
{analysis.root_cause if analysis else ""}

Attack Story:
{analysis.attack_story if analysis else ""}

Business Impact:
{analysis.business_impact if analysis else ""}

Recommendations:
{analysis.recommendations if analysis else ""}

Lessons Learned:
{analysis.lessons_learned if analysis else ""}
"""

            messages.append(
                {
                    "role": "system",
                    "content": context,
                }
            )

        messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        answer = Ollama.chat_messages(
            messages,
        )

        ConversationService.save(
            db=db,
            role="user",
            message=prompt,
            incident_id=incident.id if incident else None,
        )

        ConversationService.save(
            db=db,
            role="assistant",
            message=answer,
            incident_id=incident.id if incident else None,
        )

        return answer

    @staticmethod
    def _find_incident(
        db: Session,
        prompt: str,
    ):

        match = re.search(
            r"incident\s*#?(\d+)",
            prompt,
            re.IGNORECASE,
        )

        if not match:
            return None

        incident_id = int(
            match.group(1)
        )

        return (
            db.query(Incident)
            .filter(
                Incident.id == incident_id
            )
            .first()
        )

    @staticmethod
    def chat_stream(
        db: Session,
        prompt: str,
    ):

        incident = CopilotService._find_incident(
            db,
            prompt,
        )

        history = ConversationService.history(db)

        messages = [
            {
                "role": "system",
                "content": "You are SOCPilot, an AI SOC analyst.",
            }
        ]

        for chat in history:

            messages.append(
                {
                    "role": chat.role,
                    "content": chat.message,
                }
            )

        if incident:

            messages.append(
                {
                    "role": "system",
                    "content": f"""
Incident:
{incident.title}

Severity:
{incident.severity}

Description:
{incident.description}
""",
                }
            )

        messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        ConversationService.save(
            db,
            "user",
            prompt,
            incident.id if incident else None,
        )

        full_answer = ""

        for token in Ollama.chat_stream(messages):

            full_answer += token

            yield token

        ConversationService.save(
            db,
            "assistant",
            full_answer,
            incident.id if incident else None,
        )