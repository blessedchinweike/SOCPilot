from app.ai.ollama import Ollama
from app.ai.prompt_builder import PromptBuilder
from app.ai.prompts import RESPONSE_RECOMMENDATIONS

from app.models.incident import Incident
from app.models.campaign import Campaign
from app.models.evidence import Evidence


class RecommendationAI:

    @staticmethod
    def generate(
        incident: Incident,
        campaign: Campaign | None = None,
        evidence: list[Evidence] | None = None,
    ) -> list[str]:

        if evidence is None:
            evidence = []

        context = PromptBuilder.build(
            incident,
            campaign,
            evidence,
        )

        response = Ollama.generate(
            system_prompt=context["system"],
            user_prompt=context["user"],
        )

        return response.get(
            "recommendations",
            [],
        )