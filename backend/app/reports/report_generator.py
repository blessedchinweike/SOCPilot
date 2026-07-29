from pathlib import Path

from app.reports.pdf_builder import PDFBuilder


class ReportGenerator:

    @staticmethod
    def generate(
        incident,
        investigation,
        campaign,
        responses,
    ):

        Path("reports").mkdir(
            exist_ok=True,
        )

        filename = (
            f"reports/incident_{incident.id}.pdf"
        )

        pdf = PDFBuilder(filename)

        pdf.title(
            "SOCPilot Incident Report"
        )

        pdf.heading(
            "Executive Summary"
        )

        pdf.body(
            f"""
Incident:
{incident.title}

Severity:
{incident.severity}

Confidence:
{incident.confidence}%

Status:
{incident.status}
"""
        )

        pdf.heading(
            "MITRE ATT&CK"
        )

        pdf.body(
            f"""
Technique:
{incident.mitre_technique}

Name:
{incident.mitre_name}

Tactic:
{incident.mitre_tactic}
"""
        )

        pdf.heading(
            "Campaign"
        )

        if campaign:

            pdf.body(
                f"""
Campaign:
{campaign.name}

Confidence:
{campaign.confidence}
"""
            )

        pdf.heading(
            "AI Investigation"
        )

        pdf.body(
            investigation.summary
        )

        pdf.heading(
            "Recommended Actions"
        )

        pdf.body(
            investigation.recommendations
        )

        pdf.heading(
            "Automated Responses"
        )

        if responses:

            for r in responses:

                pdf.body(
                    f"""
Action:
{r.action}

Status:
{r.status}

Executed:
{r.executed_at}
"""
                )

        pdf.build()

        return filename