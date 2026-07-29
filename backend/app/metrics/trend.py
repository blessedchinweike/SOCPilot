from sqlalchemy import func

from app.models.incident import Incident


class TrendEngine:

    @staticmethod
    def incidents(db):

        rows = (

            db.query(

                func.date(Incident.created_at),

                func.count(Incident.id),

            )

            .group_by(

                func.date(Incident.created_at)

            )

            .all()

        )

        return [

            {

                "date": str(day),

                "count": count,

            }

            for day, count in rows

        ]
    
