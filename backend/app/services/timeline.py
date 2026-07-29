from app.timeline.builder import TimelineBuilder


class TimelineService:

    @staticmethod
    def build(incident):
        """
        Build the investigation timeline for an incident.

        This service acts as the bridge between the API
        and the timeline engine. Later it can enrich the
        timeline with:

        • Wazuh alerts
        • Investigation notes
        • AI actions
        • Response playbooks
        • Analyst activity

        """

        return TimelineBuilder.build(
            incident
        )