import asyncio

from app.db.database import SessionLocal

from app.services.wazuh_collector import WazuhCollector


async def collector_loop():

    collector = WazuhCollector()

    while True:

        db = SessionLocal()

        try:

            inserted = collector.collect(db)

            if inserted:

                print(
                    f"[Collector] {inserted} new alerts"
                )

        except Exception as e:

            print(e)

        finally:

            db.close()

        await asyncio.sleep(5)