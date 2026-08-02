import re


class IOCService:

    IP_REGEX = (
        r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"
    )

    DOMAIN_REGEX = (
        r"\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b"
    )

    HASH_REGEX = (
        r"\b[a-fA-F0-9]{32,64}\b"
    )

    EMAIL_REGEX = (
        r"\b[\w\.-]+@[\w\.-]+\.\w+\b"
    )

    URL_REGEX = (
        r"https?://[^\s]+"
    )

    @classmethod
    def extract(cls, incident):

        indicators = []

        text = " ".join(
            filter(
                None,
                [
                    incident.title,
                    incident.description,
                    incident.source_ip,
                    incident.destination_ip,
                ],
            )
        )

        # -----------------------------
        # Source IP
        # -----------------------------

        if incident.source_ip:

            indicators.append(
                {
                    "type": "IP",
                    "value": incident.source_ip,
                }
            )

        # -----------------------------
        # Destination IP
        # -----------------------------

        if incident.destination_ip:

            indicators.append(
                {
                    "type": "IP",
                    "value": incident.destination_ip,
                }
            )

        # -----------------------------
        # MITRE Technique
        # -----------------------------

        if incident.mitre_technique:

            indicators.append(
                {
                    "type": "MITRE",
                    "value": incident.mitre_technique,
                }
            )

        # -----------------------------
        # Hashes
        # -----------------------------

        for value in set(
            re.findall(
                cls.HASH_REGEX,
                text,
            )
        ):

            indicators.append(
                {
                    "type": "HASH",
                    "value": value,
                }
            )

        # -----------------------------
        # Domains
        # -----------------------------

        for value in set(
            re.findall(
                cls.DOMAIN_REGEX,
                text,
            )
        ):

            indicators.append(
                {
                    "type": "DOMAIN",
                    "value": value,
                }
            )

        # -----------------------------
        # URLs
        # -----------------------------

        for value in set(
            re.findall(
                cls.URL_REGEX,
                text,
            )
        ):

            indicators.append(
                {
                    "type": "URL",
                    "value": value,
                }
            )

        # -----------------------------
        # Emails
        # -----------------------------

        for value in set(
            re.findall(
                cls.EMAIL_REGEX,
                text,
            )
        ):

            indicators.append(
                {
                    "type": "EMAIL",
                    "value": value,
                }
            )

        return indicators