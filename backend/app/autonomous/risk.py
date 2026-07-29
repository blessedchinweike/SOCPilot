class RiskEngine:

    @staticmethod
    def calculate(incident):

        score = 0

        severity = {
            "Critical": 40,
            "High": 30,
            "Medium": 20,
            "Low": 10,
        }

        score += severity.get(
            incident.severity,
            0,
        )

        score += min(
            incident.confidence,
            30,
        )

        if incident.mitre_technique:
            score += 20

        if incident.alert_count > 10:
            score += 10

        return min(score, 100)