from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.copilot_service import CopilotService

router = APIRouter(
    prefix="/copilot",
    tags=["AI Copilot"],
)


class ChatRequest(BaseModel):
    prompt: str


@router.post("/chat")
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
):

    answer = CopilotService.chat(
        db=db,
        prompt=request.prompt,
    )

    return {
        "answer": answer,
    }


@router.post("/chat/stream")
def chat_stream(
    request: ChatRequest,
    db: Session = Depends(get_db),
):
    return StreamingResponse(
        CopilotService.chat_stream(
            db,
            request.prompt,
        ),
        media_type="text/plain",
    )