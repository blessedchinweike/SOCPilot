import json

from app.ai.context_builder import ContextBuilder
from app.ai.prompt_builder import PromptBuilder
from app.ai.provider import AIProvider


class InvestigationAI:

    @staticmethod
    def investigate(incident):
        """
        Uses the local LLM to generate an AI investigation
        for a correlated incident.
        """

        # Build a clean AI context
        context = ContextBuilder.build(incident)

        print("\n" + "=" * 80)
        print("AI CONTEXT")
        print(json.dumps(context, indent=2))
        print("=" * 80)

        # Build the prompt
        messages = PromptBuilder.build_investigation_prompt(
            context
        )

        print("\n" + "=" * 80)
        print("PROMPT SENT TO OLLAMA")
        print(json.dumps(messages, indent=2))
        print("=" * 80)

        # Ask the model
        response = AIProvider.chat(messages)

        print("\n" + "=" * 80)
        print("RAW AI RESPONSE")
        print(response)
        print("=" * 80)

        # Parse JSON if possible
        try:
            return json.loads(response)

        except json.JSONDecodeError:

            return {
                "summary": response,
                "risk": "Unknown",
                "confidence": incident.confidence,
                "impact": "Unable to determine.",
                "recommendations": [
                    "Review manually."
                ],
            }