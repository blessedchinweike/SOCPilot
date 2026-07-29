from sqlalchemy.orm import Session

from app.models.response_log import ResponseLog
from app.models.timeline import TimelineEvent

from app.response.decision_engine import DecisionEngine
from app.response.executor import ResponseExecutor

from app.services.approval_service import ApprovalService
from app.autonomous.engine import AutonomousEngine

HIGH_RISK_ACTIONS = {
    "Block Source IP",
    "Disable User",
    "Isolate Endpoint",
    "Lock Account",
}


class ResponseService:

    @staticmethod
    def generate(incident):

        return DecisionEngine.recommend(
            incident,
        )

    @staticmethod
    def execute(
        db: Session,
        incident,
    ):

        plan = DecisionEngine.recommend(
            incident,
        )

        results = []

        decision = AutonomousEngine.decide(incident,)

        for action in plan.actions:
            # High-risk actions require analyst approval
            if (action.name in HIGH_RISK_ACTIONS and not decision["auto_execute"]):


                approval = ApprovalService.create(
                    db,
                    incident,
                    action,
                )

                results.append(
                    {
                        "action": action.name,
                        "status": "Pending Approval",
                        "approval_id": approval.id,
                    }
                )

                continue

            # Safe actions execute immediately
            result = ResponseExecutor.execute(
                action,
                incident,
            )

            log = ResponseLog(
                incident_id=incident.id,
                action=action.name,
                status=result["status"],
            )

            db.add(log)

            timeline = TimelineEvent(
                incident_id=incident.id,
                event_type="Response",
                event=f"Executed response: {action.name}",
                created_by="SOCPilot",
            )

            db.add(timeline)

            results.append(result)

        db.commit()

        return {
            "incident_id": incident.id,
            "responses": results,
        }