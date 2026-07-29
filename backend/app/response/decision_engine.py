from app.ai.provider import AIProvider
from app.response.playbooks import PLAYBOOKS
from app.response.models import ResponsePlan


class DecisionEngine:

    @staticmethod
    def recommend(incident):

        actions = PLAYBOOKS.get(
            incident.title,
            PLAYBOOKS.get(
                "Brute Force",
                [],
            ),
        )

        prompt = f"""
Incident:
{incident.title}

Severity:
{incident.severity}

Confidence:
{incident.confidence}

Risk:
Recommend the best response in one paragraph.
"""

        reason = AIProvider.generate(prompt)

        return ResponsePlan(
            incident_id=incident.id,
            risk=incident.severity,
            confidence=incident.confidence,
            actions=actions,
            reason=reason,
        )