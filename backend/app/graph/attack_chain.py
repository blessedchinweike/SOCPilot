from app.graph.mitre_map import TACTIC_ORDER


class AttackChainBuilder:

    @staticmethod
    def build(incidents):

        chain = []

        ordered = sorted(
            incidents,
            key=lambda i: TACTIC_ORDER.get(
                i.mitre_tactic,
                999,
            ),
        )

        for incident in ordered:

            chain.append(
                {
                    "technique": incident.mitre_technique,
                    "name": incident.mitre_name,
                    "tactic": incident.mitre_tactic,
                    "severity": incident.severity,
                    "confidence": incident.confidence,
                }
            )

        return chain