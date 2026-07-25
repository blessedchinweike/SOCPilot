from sqlalchemy.orm import Session

from app.models.alert import Alert


def correlate(db: Session):

    alerts = (
        db.query(Alert)
        .order_by(Alert.created_at.desc())
        .limit(20)
        .all()
    )

    return alerts