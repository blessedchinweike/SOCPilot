from sqlalchemy.orm import Session

from app.ai.provider import AIProvider
from app.ai.context_builder import ContextBuilder
from app.ai.prompt_builder import PromptBuilder


class AIService:

    @staticmethod
    def ask_incident(
        db: Session,
        incident_id: int,
        question: str,
    ) -> str:

        context = ContextBuilder.build(
            db=db,
            incident_id=incident_id,
        )

        if not context["exists"]:
            return "Incident not found."

        messages = PromptBuilder.build_incident_prompt(
            context=context,
            question=question,
        )

        answer = AIProvider.chat(messages)

        return answer

    @staticmethod
    def stream_incident(
        db: Session,
        incident_id: int,
        question: str,
    ):

        context = ContextBuilder.build(
            db=db,
            incident_id=incident_id,
        )

        if not context["exists"]:
            yield "Incident not found."
            return

        messages = PromptBuilder.build_incident_prompt(
            context=context,
            question=question,
        )

        yield from AIProvider.stream(messages)