from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.ai.provider import AIProvider

from app.services.incident_service import IncidentService
from app.services.autonomous_investigation import AutonomousInvestigation


router = APIRouter(
    prefix="/copilot",
    tags=["SOCPilot AI"],
)


class ChatRequest(BaseModel):
    incident_id: int
    question: str


def build_prompt(
    workspace,
    analyst_question: str,
):

    incident = workspace["incident"]

    investigation = workspace["investigation"]

    intel = workspace["intel"]

    evidence = workspace["evidence"]

    timeline = workspace["timeline"]

    recommendations = "\n".join(
        f"- {r}"
        for r in investigation["recommendations"]
    )

    evidence_text = "\n".join(
        f"{k}: {v}"
        for k, v in evidence.items()
    )

    timeline_text = "\n".join(
        f"{step['title']} -> {step['details']}"
        for step in timeline
    )

    return f"""
You are SOCPilot.

You are an expert:

- Tier III SOC Analyst
- Digital Forensics Investigator
- Threat Hunter
- Incident Responder
- MITRE ATT&CK Specialist

Only use the supplied investigation context.

====================================================

INCIDENT

ID:
{incident.incident_id}

Title:
{incident.title}

Severity:
{incident.severity}

Status:
{incident.status}

Confidence:
{incident.confidence}%

Alerts:
{incident.alerts}

Source IP:
{incident.source_ip}

Hostname:
{incident.hostname}

Username:
{incident.username}

MITRE Technique:
{incident.mitre_technique}

====================================================

AUTONOMOUS INVESTIGATION

Risk:
{investigation["risk"]}

Confidence:
{investigation["confidence"]}

Summary:

{investigation["summary"]}

Business Impact:

{investigation["impact"]}

Recommendations

{recommendations}

====================================================

THREAT INTELLIGENCE

Country:
{intel.country}

City:
{intel.city}

Organization:
{intel.organization}

ASN:
{intel.asn}

Reputation:
{intel.reputation}

Abuse Score:
{intel.abuse_score}

Blacklisted:
{intel.blacklisted}

VPN:
{intel.vpn}

TOR:
{intel.tor}

Open Ports:
{intel.open_ports}

====================================================

FORENSIC EVIDENCE

{evidence_text}

====================================================

AUTONOMOUS INVESTIGATION TIMELINE

{timeline_text}

====================================================

ANALYST QUESTION

{analyst_question}

====================================================

Instructions

Answer like an experienced SOC analyst.

Your response MUST contain:

1. Executive Summary

2. Technical Findings

3. MITRE ATT&CK Analysis

4. Risk Assessment

5. Containment

6. Eradication

7. Recovery

8. Recommendations

Explain WHY you reached every conclusion.

Never invent evidence.

Use professional cybersecurity terminology.
"""


@router.post("/chat")
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
):

    incident = IncidentService.get_one(
        db,
        request.incident_id,
    )

    if incident is None:

        return {
            "response": "Incident not found."
        }

    workspace = AutonomousInvestigation.run(
        incident
    )

    prompt = build_prompt(
        workspace,
        request.question,
    )

    answer = AIProvider.generate(
        prompt
    )

    return {
        "response": answer
    }


@router.post("/chat/stream")
def stream_chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
):

    incident = IncidentService.get_one(
        db,
        request.incident_id,
    )

    if incident is None:

        return StreamingResponse(
            iter(["Incident not found."]),
            media_type="text/plain",
        )

    workspace = AutonomousInvestigation.run(
        incident
    )

    prompt = build_prompt(
        workspace,
        request.question,
    )

    return StreamingResponse(
        AIProvider.stream(prompt),
        media_type="text/plain",
    )