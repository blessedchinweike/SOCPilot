from app.autonomous.policy import PolicyEngine
from app.autonomous.risk import RiskEngine


class AutonomousEngine:

    @staticmethod
    def decide(incident):

        risk = RiskEngine.calculate(
            incident,
        )

        execute = PolicyEngine.can_execute(
            incident.severity,
        )

        return {

            "risk_score": risk,

            "auto_execute": execute,

        }