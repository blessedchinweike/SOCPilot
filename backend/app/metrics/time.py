from app.models.incident import Incident


class TimeMetrics:

    @staticmethod
    def mttd(db):

        incidents = db.query(Incident).all()

        values = []

        for incident in incidents:

            if incident.first_seen and incident.created_at:

                values.append(
                    (
                        incident.created_at -
                        incident.first_seen
                    ).total_seconds()
                )

        if not values:
            return 0

        return round(
            sum(values) / len(values) / 60,
            2,
        )

    @staticmethod
    def mttr(db):

        incidents = (
            db.query(Incident)
            .filter(
                Incident.status == "Resolved"
            )
            .all()
        )

        values = []

        for incident in incidents:

            if incident.created_at and incident.updated_at:

                values.append(
                    (
                        incident.updated_at -
                        incident.created_at
                    ).total_seconds()
                )

        if not values:
            return 0

        return round(
            sum(values) / len(values) / 60,
            2,
        )