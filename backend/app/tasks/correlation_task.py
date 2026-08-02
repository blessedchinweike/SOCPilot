import asyncio
import traceback

from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.services.incident_service import IncidentService


async def correlation_loop():

    while True:

        db: Session = SessionLocal()

        try:

            IncidentService.process(db)

        except Exception as e:

            print(f"[Correlation Worker] {e}")

            traceback.print_exc()

        finally:

            db.close()

        await asyncio.sleep(5)