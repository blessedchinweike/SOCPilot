from sqlalchemy import func

from app.models.incident import Incident


class SourceMetrics:

    @staticmethod
    def top(db):

        rows = (

            db.query(

                Incident.source_ip,

                func.count(),

            )

            .group_by(

                Incident.source_ip

            )

            .order_by(

                func.count().desc()

            )

            .limit(10)

            .all()

        )

        return [

            {

                "ip": ip,

                "count": count,

            }

            for ip, count in rows

        ]