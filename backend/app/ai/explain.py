class ExplainableAI:

    @staticmethod
    def explain(
        incident,
        ai,
    ):

        reasons = []

        evidence = []

        if incident.source_ip:

            reasons.append(
                "Source IP identified."
            )

            evidence.append(
                incident.source_ip
            )

        if incident.mitre_technique:

            reasons.append(
                f"MITRE technique {incident.mitre_technique} detected."
            )

            evidence.append(
                incident.mitre_name
            )

        if incident.alert_count > 10:

            reasons.append(
                "Large number of correlated alerts."
            )

        if incident.confidence > 80:

            reasons.append(
                "High confidence from correlation engine."
            )

        return {

            "risk": ai["risk"],

            "confidence": ai["confidence"],

            "summary": ai["summary"],

            "impact": ai["impact"],

            "recommendations": ai["recommendations"],

            "reasoning": reasons,

            "evidence": evidence,

        }