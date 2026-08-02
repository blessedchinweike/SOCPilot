
from app.providers.base_provider import BaseProvider


class GreyNoiseProvider(BaseProvider):

    provider_name = "GreyNoise"

    def supports(self, indicator_type):

        return indicator_type == "IP"

    def lookup(self, indicator):

        return {
            "provider": self.provider_name,
            "indicator": indicator,
            "risk": "Unknown",
            "confidence": 0,
            "summary": "",
            "raw": {},
        }