from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from pydantic import BaseModel

from sqlalchemy.orm import Session

from app.db.database import get_db
from app.ai.service import AIService

router = APIRouter(
    prefix="/copilot",
    tags=["AI Copilot"],
)


class ChatRequest(BaseModel):
    incident_id: int
    question: str


@router.post("/chat")
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
):
    answer = AIService.ask_incident(
        db=db,
        incident_id=request.incident_id,
        question=request.question,
    )

    return {
        "answer": answer
    }


@router.post("/chat/stream")
def stream_chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
):

    def generate():

        yield from AIService.stream_incident(
            db=db,
            incident_id=request.incident_id,
            question=request.question,
        )

    return StreamingResponse(
        generate(),
        media_type="text/plain",
    )