from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.db.database import get_db
from app.models.incident_note import IncidentNote

router = APIRouter(
    prefix="/incident-notes",
    tags=["Incident Notes"],
)


class NoteCreate(BaseModel):
    incident_id: int
    author: str
    note: str


@router.get("/{incident_id}")
def get_notes(
    incident_id: int,
    db: Session = Depends(get_db),
):
    """
    Retrieve every note attached to an incident.
    """

    return (
        db.query(IncidentNote)
        .filter(
            IncidentNote.incident_id == incident_id
        )
        .order_by(
            IncidentNote.created_at.asc()
        )
        .all()
    )


@router.post("/")
def create_note(
    request: NoteCreate,
    db: Session = Depends(get_db),
):
    """
    Create a new investigation note.
    """

    note = IncidentNote(
        incident_id=request.incident_id,
        author=request.author,
        note=request.note,
    )

    db.add(note)
    db.commit()
    db.refresh(note)

    return {
        "message": "Note created successfully.",
        "note": note,
    }


@router.delete("/{note_id}")
def delete_note(
    note_id: int,
    db: Session = Depends(get_db),
):
    """
    Delete a note.
    """

    note = (
        db.query(IncidentNote)
        .filter(
            IncidentNote.id == note_id
        )
        .first()
    )

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found.",
        )

    db.delete(note)
    db.commit()

    return {
        "message": "Note deleted successfully."
    }