from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.campaign import Campaign

from app.services.campaign_service import (
    CampaignService,
)

router = APIRouter(
    prefix="/attack-chain",
    tags=["Attack Chain"],
)


@router.get("/{campaign_id}")

def attack_chain(
    campaign_id: int,
    db: Session = Depends(get_db),
):

    campaign = (
        db.query(Campaign)
        .filter(
            Campaign.id == campaign_id
        )
        .first()
    )

    return CampaignService.build_attack_chain(
        campaign
    )