from app.ai.context_builder import ContextBuilder
from app.ai.prompt_builder import PromptBuilder
from app.ai.ollama import Ollama


class AIAnalyst:
   

    @staticmethod
    def chat(prompt: str) -> str:

        return Ollama.chat(prompt)

    @staticmethod
    def analyze(
        db,
        incident,
    ):
        ...
    @staticmethod
    def analyze(
        db,
        incident,
    ):
        """
        Build the AI context, generate the prompt,
        send it to Ollama, and return a normalized response.
        """

        # Build context
        context = ContextBuilder.build(
            db=db,
            incident=incident,
        )

        # Build prompts
        prompt = PromptBuilder.build(
            context,
        )

        # Generate AI response
        result = Ollama.generate_json(
            prompt["system"],
            prompt["user"],
        )

        # Normalize fields so the rest of SOCPilot
        # always receives the same structure.
        return {

            "executive_summary": result.get(
                "executive_summary",
                "",
            ),

            "technical_summary": result.get(
                "technical_summary",
                "",
            ),

            "root_cause": result.get(
                "root_cause",
                "",
            ),

            "attack_story": result.get(
                "attack_story",
                "",
            ),

            "attack_chain": result.get(
                "attack_chain",
                [],
            ),

            "mitre_analysis": result.get(
                "mitre_analysis",
                [],
            ),

            "ioc_summary": result.get(
                "ioc_summary",
                [],
            ),

            "affected_assets": result.get(
                "affected_assets",
                [],
            ),

            "business_impact": result.get(
                "business_impact",
                "",
            ),

            "severity": result.get(
                "severity",
                incident.severity,
            ),

            "confidence": float(
                result.get(
                    "confidence",
                    incident.confidence,
                )
            ),

            "recommendations": result.get(
                "recommendations",
                [],
            ),

            "containment": result.get(
                "containment",
                [],
            ),

            "eradication": result.get(
                "eradication",
                [],
            ),

            "recovery": result.get(
                "recovery",
                [],
            ),

            "lessons_learned": result.get(
                "lessons_learned",
                "",
            ),
        }