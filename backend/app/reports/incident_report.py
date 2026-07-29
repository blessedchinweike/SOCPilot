from app.reports.pdf import PDFBuilder


class IncidentReport:

    @staticmethod
    def generate(
        incident,
        investigation,
    ):

        filename = f"reports/incident_{incident.id}.pdf"

        sections = [

            (
                "Incident",

                f"""
Title: {incident.title}<br/>
Severity: {incident.severity}<br/>
Confidence: {incident.confidence}
""",
            ),

            (
                "MITRE ATT&CK",

                f"""
Technique: {incident.mitre_technique}<br/>
Name: {incident.mitre_name}<br/>
Tactic: {incident.mitre_tactic}
""",
            ),

            (
                "AI Summary",

                investigation.summary,
            ),

            (
                "Impact",

                investigation.impact,
            ),

            (
                "Risk",

                investigation.risk,
            ),

            (
                "Recommendations",

                investigation.recommendations,
            ),

        ]

        return PDFBuilder.build(

            filename,

            f"SOCPilot Incident Report #{incident.id}",

            sections,

        )