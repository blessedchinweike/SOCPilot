import json


class PromptBuilder:

    @staticmethod
    def build_investigation_prompt(context: dict):

        incident = context["incident"]

        system_prompt = """
You are SOCPilot, an expert Senior Security Operations Center (SOC) Analyst.

Your task is to analyse cybersecurity incidents.

Return ONLY valid JSON.

Do NOT include markdown.
Do NOT include explanations.
Do NOT wrap the JSON in code blocks.

Use this exact schema:

{
    "summary": "...",
    "risk": "...",
    "confidence": 95,
    "impact": "...",
    "recommendations": [
        "...",
        "...",
        "..."
    ]
}
"""

        user_prompt = f"""
Incident Details:

{json.dumps(incident, indent=2)}

Analyse this incident professionally.
"""

        return [
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ]