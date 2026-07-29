from sqlalchemy.orm import Session

from app.models.alert import Alert

from app.correlation.engine import correlate

from app.ai.context_builder import ContextBuilder
from app.ai.prompt_builder import PromptBuilder
from app.ai.provider import AIProvider
from app.ai.memory import ConversationMemory


class AIService:

    @staticmethod
    def _get_incident(
        db: Session,
        incident_id: int,
    ):

        alerts = db.query(Alert).all()

        incidents = correlate(alerts)

        incident = next(
            (
                i
                for i in incidents
                if i.incident_id == incident_id
            ),
            None,
        )

        return incident

    @staticmethod
    def ask_incident(
        db: Session,
        incident_id: int,
        question: str,
    ) -> str:

        incident = AIService._get_incident(
            db,
            incident_id,
        )

        if incident is None:
            return "Incident not found."

        context = ContextBuilder.build(
            incident
        )

        prompt = PromptBuilder.build(
            context=context,
            question=question,
        )

        history = ConversationMemory.history(
            incident_id
        )

        ConversationMemory.add_user(
            incident_id,
            question,
        )

        answer = AIProvider.generate(
            prompt=prompt,
            history=history,
        )

        ConversationMemory.add_assistant(
            incident_id,
            answer,
        )

        return answer

    @staticmethod
    def stream_incident(
        db: Session,
        incident_id: int,
        question: str,
    ):

        incident = AIService._get_incident(
            db,
            incident_id,
        )

        if incident is None:
            yield "Incident not found."
            return

        context = ContextBuilder.build(
            incident
        )

        prompt = PromptBuilder.build(
            context=context,
            question=question,
        )

        history = ConversationMemory.history(
            incident_id
        )

        ConversationMemory.add_user(
            incident_id,
            question,
        )

        response = ""

        for token in AIProvider.stream(
            prompt=prompt,
            history=history,
        ):

            response += token

            yield token

        ConversationMemory.add_assistant(
            incident_id,
            response,
        )

    @staticmethod
    def clear_memory(
        incident_id: int,
    ):

        ConversationMemory.clear(
            incident_id
        )