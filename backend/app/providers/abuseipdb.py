from app.providers.base_provider import BaseProvider


class AbuseIPDBProvider(BaseProvider):

    provider_name = "AbuseIPDB"

    def supports(self, indicator_type: str):

        return indicator_type == "IP"

    def lookup(self, indicator: str):

        # TODO:
        # Call AbuseIPDB API

        return {
            "provider": self.provider_name,
            "indicator": indicator,
            "risk": "Unknown",
            "confidence": 0,
            "summary": "",
            "raw": {},
        }