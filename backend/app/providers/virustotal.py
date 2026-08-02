from app.providers.base_provider import BaseProvider


class VirusTotalProvider(BaseProvider):

    provider_name = "VirusTotal"

    def supports(self, indicator_type):

        return indicator_type in [
            "IP",
            "HASH",
            "DOMAIN",
            "URL",
        ]

    def lookup(self, indicator):

        return {
            "provider": self.provider_name,
            "indicator": indicator,
            "risk": "Unknown",
            "confidence": 0,
            "summary": "",
            "raw": {},
        }