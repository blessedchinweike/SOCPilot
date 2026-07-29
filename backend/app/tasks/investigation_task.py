import asyncio

from sqlalchemy.orm import Session

from app.db.database import SessionLocal

from app.services.incident_service import IncidentService
from app.services.investigation_service import InvestigationService


async def investigation_loop():

    while True:

        db: Session = SessionLocal()

        try:

            incidents = IncidentService.get_all(db)

            for incident in incidents:

                InvestigationService.investigate(
                    incident
                )

        except Exception as e:

            print(
                f"[Investigation Worker] {e}"
            )

        finally:

            db.close()

        await asyncio.sleep(10)