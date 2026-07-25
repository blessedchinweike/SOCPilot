from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.collectors.wazuh import normalize_wazuh_alert
from app.db.database import get_db
from app.services.event_service import save_event

router = APIRouter(
    prefix="/collectors",
    tags=["Collectors"]
)


@router.post("/wazuh")
def receive_wazuh_alert(
    payload: dict,
    db: Session = Depends(get_db)
):
    """
    Receive a raw Wazuh alert,
    normalize it,
    save it,
    return confirmation.
    """

    event = normalize_wazuh_alert(payload)

    saved = save_event(db, event)

    return {
        "message": "Alert received successfully.",
        "event_id": saved.id,
        "rule_id": saved.rule_id,
        "agent": saved.agent_name
    }