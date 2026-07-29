from sqlalchemy import func

from app.models.incident import Incident


class MITREMetrics:

    @staticmethod
    def top(db):

        rows = (

            db.query(

                Incident.mitre_technique,

                func.count(Incident.id),

            )

            .group_by(

                Incident.mitre_technique

            )

            .order_by(

                func.count(Incident.id).desc()

            )

            .limit(10)

            .all()

        )

        return [

            {

                "technique": t,

                "count": c,

            }

            for t, c in rows

        ]