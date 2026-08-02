from sqlalchemy.orm import Session

from app.models.metric import Metric


class MetricsService:

    @staticmethod
    def record(
        db: Session,
        component: str,
        metric: str,
        value: float,
        unit="ms",
    ):

        db.add(

            Metric(

                component=component,

                metric=metric,

                value=value,

                unit=unit,

            )

        )