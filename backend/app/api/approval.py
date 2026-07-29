from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.services.approval_service import ApprovalService

router = APIRouter(
    prefix="/approval",
    tags=["Approval"],
)


@router.post("/{approval_id}")

def approve(
    approval_id: int,
    analyst: str,
    db: Session = Depends(get_db),
):

    return ApprovalService.approve(
        db,
        approval_id,
        analyst,
    )