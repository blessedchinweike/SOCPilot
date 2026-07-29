from datetime import datetime

from app.models.approval import Approval
from app.models.incident import Incident

from app.response.models import ResponseAction
from app.response.executor import ResponseExecutor

from app.models.response_log import ResponseLog
from app.models.timeline import TimelineEvent


class ApprovalService:

    @staticmethod
    def create(
        db,
        incident,
        action,
    ):

        approval = Approval(

            incident_id=incident.id,

            action=action.name,

            status="Pending",

        )

        db.add(approval)

        db.commit()

        db.refresh(approval)

        return approval

    @staticmethod
    def approve(
        db,
        approval_id,
        analyst,
    ):

        approval = (

            db.query(Approval)

            .filter(
                Approval.id == approval_id
            )

            .first()

        )

        if not approval:

            return {
                "error": "Approval not found"
            }

        incident = (

            db.query(Incident)

            .filter(
                Incident.id == approval.incident_id
            )

            .first()

        )

        action = ResponseAction(

            name=approval.action,

            description=approval.action,

        )

        result = ResponseExecutor.execute(
            action,
            incident,
        )

        approval.status = "Executed"

        approval.approved_by = analyst

        approval.approved_at = datetime.utcnow()

        log = ResponseLog(

            incident_id=incident.id,

            action=approval.action,

            status=result["status"],

        )

        db.add(log)

        timeline = TimelineEvent(

            incident_id=incident.id,

            event_type="Response",

            event=f"{approval.action} approved and executed by {analyst}",

            created_by=analyst,

        )

        db.add(timeline)

        db.commit()

        db.refresh(approval)

        return {

            "approval": approval,

            "result": result,

        }