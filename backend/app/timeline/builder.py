from datetime import datetime

from app.schemas.incident import Incident
from app.timeline.schemas import TimelineEvent


class TimelineBuilder:

    @staticmethod
    def build(incident: Incident):

        now = datetime.now()

        return [

            TimelineEvent(
                time=now.strftime("%H:%M:%S"),
                title="Alert Detected",
                description=f"{incident.alerts} security alerts were received."
            ),

            TimelineEvent(
                time=now.strftime("%H:%M:%S"),
                title="Correlation",
                description=(
                    f"Alerts from {incident.source_ip} "
                    "were grouped into one incident."
                ),
            ),

            TimelineEvent(
                time=now.strftime("%H:%M:%S"),
                title="MITRE Mapping",
                description=(
                    f"{incident.mitre_technique} - "
                    f"{incident.mitre_name}"
                ),
            ),

            TimelineEvent(
                time=now.strftime("%H:%M:%S"),
                title="Severity Assessment",
                description=(
                    f"Severity classified as "
                    f"{incident.severity} "
                    f"({incident.confidence}% confidence)."
                ),
            ),

            TimelineEvent(
                time=now.strftime("%H:%M:%S"),
                title="AI Investigation",
                description="SOCPilot completed the AI investigation."
            ),

        ]