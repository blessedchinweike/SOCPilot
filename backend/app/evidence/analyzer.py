class EvidenceAnalyzer:

    @staticmethod
    def classify(item):

        if item["type"] == "MITRE":
            return "Attack Technique"

        if item["type"] == "Source IP":
            return "IOC"

        return "General"