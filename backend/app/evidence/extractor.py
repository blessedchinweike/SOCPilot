import re


class EvidenceExtractor:

    HASH = r"[A-Fa-f0-9]{32,64}"

    IPV4 = r"(?:\d{1,3}\.){3}\d{1,3}"

    EMAIL = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    @staticmethod
    def extract(text):

        return {

            "hashes": re.findall(
                EvidenceExtractor.HASH,
                text,
            ),

            "ips": re.findall(
                EvidenceExtractor.IPV4,
                text,
            ),

            "emails": re.findall(
                EvidenceExtractor.EMAIL,
                text,
            ),

        }