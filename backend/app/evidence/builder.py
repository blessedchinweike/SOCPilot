from app.evidence.collector import EvidenceCollector
from app.evidence.analyzer import EvidenceAnalyzer
from app.evidence.risk import EvidenceRisk


class EvidenceBuilder:

    @staticmethod
    def build(incident):

        collected = EvidenceCollector.collect(
            incident
        )

        results = []

        for item in collected:

            results.append(

                {

                    "type": item["type"],

                    "value": item["value"],

                    "classification": (
                        EvidenceAnalyzer.classify(item)
                    ),

                    "risk": (
                        EvidenceRisk.calculate(item)
                    ),

                }

            )

        return results