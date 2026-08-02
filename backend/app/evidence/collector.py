class EvidenceCollector:

    @staticmethod
    def collect(incident):

        evidence = []

        if incident.source_ip:
            evidence.append(
                {
                    "type": "Source IP",
                    "value": incident.source_ip,
                }
            )

        if incident.destination_ip:
            evidence.append(
                {
                    "type": "Destination IP",
                    "value": incident.destination_ip,
                }
            )

        if incident.mitre_technique:
            evidence.append(
                {
                    "type": "MITRE",
                    "value": incident.mitre_technique,
                }
            )

        return evidence