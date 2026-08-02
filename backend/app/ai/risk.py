from app.models.incident import Incident
from app.models.evidence import Evidence


class RiskEngine:
    """
    Calculates a dynamic risk score for an incident.

    Final Score = Base Severity
                + Confidence
                + MITRE
                + Evidence
    """

    MAX_SCORE = 100

    SEVERITY_SCORES = {
        "Low": 20,
        "Medium": 40,
        "High": 70,
        "Critical": 90,
    }

    EVIDENCE_SCORES = {
        "malicious_ip": 10,
        "ip": 8,
        "hash": 8,
        "file_hash": 8,
        "process": 6,
        "powershell": 8,
        "registry": 5,
        "credential": 10,
        "user": 5,
        "domain": 4,
        "url": 5,
    }

    @classmethod
    def calculate(
        cls,
        incident: Incident,
        evidence: list[Evidence],
    ) -> dict:

        score = 0

        score += cls._severity_score(incident)

        score += cls._confidence_score(incident)

        score += cls._mitre_score(incident)

        score += cls._evidence_score(evidence)

        score = min(score, cls.MAX_SCORE)

        return {
            "score": score,
            "level": cls._risk_level(score),
        }

    @classmethod
    def _severity_score(
        cls,
        incident: Incident,
    ) -> int:

        return cls.SEVERITY_SCORES.get(
            incident.severity,
            20,
        )

    @staticmethod
    def _confidence_score(
        incident: Incident,
    ) -> int:

        confidence = incident.confidence or 0

        confidence = max(
            0,
            min(confidence, 100),
        )

        return int(confidence * 0.2)

    @staticmethod
    def _mitre_score(
        incident: Incident,
    ) -> int:

        score = 0

        if incident.mitre_technique:
            score += 15

        if incident.mitre_tactic:
            score += 10

        return score

    @classmethod
    def _evidence_score(
        cls,
        evidence: list[Evidence],
    ) -> int:

        score = 0

        for item in evidence:

            evidence_type = (
                item.evidence_type or ""
            ).lower()

            score += cls.EVIDENCE_SCORES.get(
                evidence_type,
                2,
            )

        return score

    @staticmethod
    def _risk_level(
        score: int,
    ) -> str:

        if score >= 90:
            return "Critical"

        if score >= 70:
            return "High"

        if score >= 40:
            return "Medium"

        return "Low"