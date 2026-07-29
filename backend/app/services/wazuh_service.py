from requests.auth import HTTPBasicAuth
import requests

from app.core.config import settings
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class WazuhService:
    """
    Reads alerts directly from the Wazuh Indexer.
    """

    def __init__(self):
        self.base_url = settings.WAZUH_INDEXER_URL

        self.auth = HTTPBasicAuth(
            settings.WAZUH_INDEXER_USERNAME,
            settings.WAZUH_INDEXER_PASSWORD,
        )

        self.headers = {
            "Content-Type": "application/json",
        }

    def latest_alerts(self, size: int = 50):

        body = {
            "size": size,
            "sort": [
                {
                    "@timestamp": {
                        "order": "desc"
                    }
                }
            ]
        }

        response = requests.post(
            f"{self.base_url}/wazuh-alerts-*/_search",
            auth=self.auth,
            headers=self.headers,
            json=body,
            verify=False,
            timeout=30,
        )

        response.raise_for_status()

        hits = response.json()["hits"]["hits"]

        return [hit["_source"] for hit in hits]