from sqlalchemy.orm import Session

from app.models.copilot_conversation import CopilotConversation


class ConversationService:

    @staticmethod
    def save(
        db: Session,
        role: str,
        message: str,
        incident_id: int | None = None,
    ) -> CopilotConversation:

        chat = CopilotConversation(
            role=role,
            message=message,
            incident_id=incident_id,
        )

        db.add(chat)
        db.commit()
        db.refresh(chat)

        return chat

    @staticmethod
    def history(
        db: Session,
        limit: int = 10,
    ) -> list[CopilotConversation]:

        conversations = (
            db.query(CopilotConversation)
            .order_by(
                CopilotConversation.created_at.desc()
            )
            .limit(limit)
            .all()
        )

        return list(reversed(conversations))