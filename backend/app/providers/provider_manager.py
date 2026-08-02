from app.providers.abuseipdb import AbuseIPDBProvider
from app.providers.virustotal import VirusTotalProvider
from app.providers.greynoise import GreyNoiseProvider
from app.providers.shodan import ShodanProvider
from app.providers.whois import WhoisProvider


class ProviderManager:

    providers = [

        AbuseIPDBProvider(),

        VirusTotalProvider(),

        GreyNoiseProvider(),

        ShodanProvider(),

        WhoisProvider(),

    ]

    @classmethod
    def lookup(cls, indicator):

        results = []

        for provider in cls.providers:

            if provider.supports(
                indicator["type"]
            ):

                results.append(
                    provider.lookup(
                        indicator["value"]
                    )
                )

        return results