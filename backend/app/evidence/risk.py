class EvidenceRisk:

    @staticmethod
    def calculate(item):

        if item["type"] == "MITRE":
            return "High"

        if item["type"] == "Source IP":
            return "Medium"

        return "Low"