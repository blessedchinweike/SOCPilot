class ContextBuilder:

    @staticmethod
    def build(incident):

        return {

            "incident": {

                "incident_id": incident.incident_id,

                "title": incident.title,

                "severity": incident.severity,

                "confidence": incident.confidence,

                "status": incident.status,

                "source_ip": incident.source_ip,

                "alerts": incident.alerts,

                "mitre_technique": incident.mitre_technique,

                "mitre_name": incident.mitre_name,

                "mitre_tactic": incident.mitre_tactic,
            }

        }