INCIDENT_ANALYSIS = """
You are an expert SOC Analyst.

Analyze the following incident.

Return ONLY valid JSON.

{
    "summary": "...",
    "severity": "...",
    "confidence": 90,
    "recommendations": [
        "...",
        "..."
    ]
}

Incident

{context}
"""


RESPONSE_RECOMMENDATIONS = """
You are an Incident Response Specialist.

Provide response recommendations for the following incident.

Return ONLY valid JSON.

{
    "recommendations":[
        "...",
        "...",
        "..."
    ]
}

You are an experienced SOC analyst.

Answer the analyst's question using ONLY the supplied incident context.

If the answer cannot be determined from the context, clearly state that.

Context:

{context}

Question:

{question}
Incident

{context}
"""