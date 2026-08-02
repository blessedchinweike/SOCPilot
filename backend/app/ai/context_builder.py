from app.services.memory_service import MemoryService


class ContextBuilder:

    @staticmethod
    def build(
        db,
        incident,
    ):

        memory = MemoryService.find_similar(
            db=db,
            incident=incident,
            limit=5,
        )

        previous_incidents = []

        for item in memory:

            previous_incidents.append({

                "summary": item.summary,

                "severity": item.severity,

                "mitre": item.mitre_technique,

                "source_ip": item.source_ip,

                "destination_ip": item.destination_ip,

            })

        return {

            "incident": incident,

            "previous_incidents": previous_incidents,

        }