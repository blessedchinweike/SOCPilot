import asyncio
import traceback

from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.services.incident_service import IncidentService
from app.services.investigation_service import InvestigationService
from app.services.analysis_service import AnalysisService


async def investigation_loop():

    while True:

        db: Session = SessionLocal()

        try:

            incidents = IncidentService.get_all(db)

            print(
                f"[Investigation Worker] Found {len(incidents)} incidents."
            )

            for incident in incidents:

                print(
                    f"[Investigation Worker] Processing Incident #{incident.id}"
                )

                investigation = InvestigationService.create(
                    db=db,
                    incident=incident,
                )

                print(
                    "[Investigation Worker] Investigation ready."
                )

                analysis = AnalysisService.analyze(
                    db=db,
                    incident=incident,
                )

                print(
                    "[Investigation Worker] Analysis completed."
                )

                InvestigationService.update_report(
                    db=db,
                    investigation=investigation,

                    executive_summary=analysis.executive_summary,

                    technical_analysis=analysis.technical_summary,

                    attack_story=analysis.attack_story,

                    mitre_mapping=analysis.mitre_analysis,

                    iocs=analysis.ioc_summary,

                    business_impact=analysis.business_impact,

                    containment_actions=analysis.containment,

                    eradication_steps=analysis.eradication,

                    recovery_plan=analysis.recovery,

                    lessons_learned=analysis.lessons_learned,

                    risk=analysis.severity,

                    confidence=analysis.confidence,
                )

                db.commit()

                print(
                    f"[Investigation Worker] Incident #{incident.id} completed."
                )

        except Exception:

            db.rollback()

            print(
                "\n========== INVESTIGATION WORKER ERROR ==========\n"
            )

            traceback.print_exc()

            print(
                "\n===============================================\n"
            )

        finally:

            db.close()

        await asyncio.sleep(10)