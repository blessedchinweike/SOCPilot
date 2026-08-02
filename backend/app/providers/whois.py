from app.providers.base_provider import BaseProvider


class WhoisProvider(BaseProvider):

    provider_name = "WHOIS"

    def supports(self, indicator_type):

        return indicator_type == "DOMAIN"

    def lookup(self, indicator):

        return {
            "provider": self.provider_name,
            "indicator": indicator,
            "risk": "Unknown",
            "confidence": 0,
            "summary": "",
            "raw": {},
        }