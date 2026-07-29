from sqlalchemy.orm import Session

from app.models.campaign import Campaign
from app.ai.campaign_ai import CampaignAI
from app.graph.attack_chain import (
    AttackChainBuilder,
)
from app.models import campaign


class CampaignService:

    SCORE_THRESHOLD = 70

    @staticmethod
    def similarity(existing, incident) -> int:
        """
        Calculate similarity score between an existing
        incident and a new incident.
        """

        score = 0

        # Source IP
        if (
            existing.source_ip
            and incident.source_ip
            and existing.source_ip == incident.source_ip
        ):
            score += 30

        # Destination IP
        if (
            existing.destination_ip
            and incident.destination_ip
            and existing.destination_ip == incident.destination_ip
        ):
            score += 15

        # MITRE Technique
        if (
            existing.mitre_technique
            and incident.mitre_technique
            and existing.mitre_technique == incident.mitre_technique
        ):
            score += 25

        # MITRE Tactic
        if (
            existing.mitre_tactic
            and incident.mitre_tactic
            and existing.mitre_tactic == incident.mitre_tactic
        ):
            score += 10

        # Username (Future Expansion)
        if (
            getattr(existing, "username", None)
            and getattr(incident, "username", None)
            and existing.username == incident.username
        ):
            score += 10

        # Hostname (Future Expansion)
        if (
            getattr(existing, "hostname", None)
            and getattr(incident, "hostname", None)
            and existing.hostname == incident.hostname
        ):
            score += 10

        return score

    @staticmethod
    def detect(
        db: Session,
        incident,
    ):
        """
        Determine whether the incident belongs to an
        existing active campaign.
        """

        campaigns = (
            db.query(Campaign)
            .filter(
                Campaign.status == "Active"
            )
            .all()
        )

        best_campaign = None
        best_score = 0

        for campaign in campaigns:

            for existing in campaign.incidents:

                score = CampaignService.similarity(
                    existing,
                    incident,
                )

                if score > best_score:
                    best_score = score
                    best_campaign = campaign

        if best_score >= CampaignService.SCORE_THRESHOLD:
            return best_campaign

        return None

    @staticmethod
    def create(
        db: Session,
        incident,
    ):
        """
        Create a brand-new AI-generated campaign.
        """

        ai = CampaignAI.analyze(
            [incident]
        )

        campaign = Campaign(
            name=ai.get(
                "name",
                f"{incident.mitre_technique} Campaign",
            ),
            summary=ai.get(
                "summary",
                "",
            ),
            risk=ai.get(
                "risk",
                incident.severity,
            ),
            confidence=ai.get(
                "confidence",
                incident.confidence,
            ),
            attack_type=ai.get(
                "attack_type",
                "Unknown",
            ),
            recommendations="\n".join(
                ai.get(
                    "recommendations",
                    [],
                )
            ),
            status="Active",
            first_seen=incident.first_seen,
            last_seen=incident.last_seen,
        )

        db.add(campaign)
        db.commit()
        db.refresh(campaign)

        return campaign

    @staticmethod
    def update(
        db: Session,
        campaign,
        incident,
    ):
        """
        Update campaign metadata whenever a new
        incident joins the campaign.
        """

        if (
            campaign.last_seen is None
            or incident.last_seen > campaign.last_seen
        ):
            campaign.last_seen = incident.last_seen

        if incident.confidence > campaign.confidence:
            campaign.confidence = incident.confidence

        severity_rank = {
            "Low": 1,
            "Medium": 2,
            "High": 3,
            "Critical": 4,
        }

        if (
            severity_rank.get(
                incident.severity,
                0,
            )
            >
            severity_rank.get(
                campaign.risk,
                0,
            )
        ):
            campaign.risk = incident.severity

        db.commit()
        db.refresh(campaign)

        @staticmethod
        def build_attack_chain(campaign):

            return AttackChainBuilder.build(
               campaign.incidents
    )
        return campaign