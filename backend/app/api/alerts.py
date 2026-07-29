from fastapi import APIRouter

from sqlalchemy.orm import Session

from fastapi import Depends

from app.db.database import SessionLocal

from app.models.alert import Alert


router = APIRouter(
    prefix="/alerts",
    tags=["Alerts"],
)


def get_db():

    db = SessionLocal()

    try:

        yield db

    finally:

        db.close()


@router.get("/")
def alerts(db: Session = Depends(get_db)):

    return (
        db.query(Alert)
        .order_by(
            Alert.timestamp.desc()
        )
        .limit(100)
        .all()
    )