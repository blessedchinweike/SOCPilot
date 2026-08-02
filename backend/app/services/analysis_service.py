import json

from sqlalchemy.orm import Session

from app.models.incident_analysis import IncidentAnalysis
from app.ai.analyst import AIAnalyst


class AnalysisService:

    @staticmethod
    def analyze(
        db: Session,
        incident,
    ) -> IncidentAnalysis:

        analysis = (
            db.query(IncidentAnalysis)
            .filter(
                IncidentAnalysis.incident_id == incident.id
            )
            .first()
        )

        ai = AIAnalyst.analyze(
            db=db,
            incident=incident,
        )

        if analysis is None:

            analysis = IncidentAnalysis(
                incident_id=incident.id,
            )

            db.add(analysis)

        analysis.executive_summary = ai.get(
            "executive_summary",
            "",
        )

        analysis.technical_summary = ai.get(
            "technical_summary",
            "",
        )

        analysis.root_cause = ai.get(
            "root_cause",
            "",
        )

        analysis.attack_story = ai.get(
            "attack_story",
            "",
        )

        analysis.attack_chain = json.dumps(
            ai.get(
                "attack_chain",
                [],
            )
        )

        analysis.mitre_analysis = json.dumps(
            ai.get(
                "mitre_analysis",
                [],
            )
        )

        analysis.ioc_summary = json.dumps(
            ai.get(
                "ioc_summary",
                [],
            )
        )

        analysis.affected_assets = json.dumps(
            ai.get(
                "affected_assets",
                [],
            )
        )

        analysis.business_impact = ai.get(
            "business_impact",
            "",
        )

        analysis.severity = ai.get(
            "severity",
            incident.severity,
        )

        analysis.confidence = float(
            ai.get(
                "confidence",
                incident.confidence,
            )
        )

        analysis.recommendations = json.dumps(
            ai.get(
                "recommendations",
                [],
            )
        )

        analysis.containment = json.dumps(
            ai.get(
                "containment",
                [],
            )
        )

        analysis.eradication = json.dumps(
            ai.get(
                "eradication",
                [],
            )
        )

        analysis.recovery = json.dumps(
            ai.get(
                "recovery",
                [],
            )
        )

        analysis.lessons_learned = ai.get(
            "lessons_learned",
            "",
        )

        analysis.model = "llama3.2:3b"

        db.commit()

        db.refresh(analysis)

        print("\n========== AI RESPONSE ==========")
        print(ai)
        print("================================\n")

        return analysis