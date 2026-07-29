from datetime import datetime

from app.services.investigation_service import InvestigationService
from app.services.threat_intel import ThreatIntelService
from app.services.evidence_service import EvidenceService


class AutonomousInvestigation:

    @staticmethod
    def run(incident):

        steps = []

        def add_step(title: str, details: str):

            steps.append(
                {
                    "title": title,
                    "details": details,
                    "status": "completed",
                    "timestamp": datetime.utcnow().isoformat(),
                }
            )

        # -------------------------------------------------
        # Step 1
        # -------------------------------------------------

        add_step(
            "Incident Loaded",
            f"Loaded Incident #{incident.incident_id}",
        )

        # -------------------------------------------------
        # Step 2
        # -------------------------------------------------

        investigation = InvestigationService.investigate(
            incident
        )

        add_step(
            "AI Investigation",
            investigation["summary"],
        )

        # -------------------------------------------------
        # Step 3
        # -------------------------------------------------

        intel = ThreatIntelService.lookup(
            incident.source_ip
        )

        add_step(
            "Threat Intelligence",
            f"Reputation: {intel.reputation}",
        )

        # -------------------------------------------------
        # Step 4
        # -------------------------------------------------

        evidence = EvidenceService.collect(
            incident
        )

        add_step(
            "Evidence Collection",
            "Collected forensic artefacts",
        )

        # -------------------------------------------------
        # Step 5
        # -------------------------------------------------

        add_step(
            "Risk Assessment",
            investigation["risk"],
        )

        # -------------------------------------------------
        # Step 6
        # -------------------------------------------------

        add_step(
            "Recommendations Generated",
            "Incident response actions prepared",
        )

        # -------------------------------------------------

        return {

            "incident": incident,

            "investigation": investigation,

            "intel": intel,

            "evidence": evidence,

            "timeline": steps,

        }