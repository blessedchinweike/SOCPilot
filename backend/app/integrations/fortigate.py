import requests

from app.core.config import settings


class FortiGate:

    @staticmethod
    def block_ip(ip):

        headers = {

            "Authorization":

            f"Bearer {settings.FORTIGATE_TOKEN}"

        }

        payload = {

            "name": f"SOCPilot-{ip}",

            "subnet": f"{ip}/32",

        }

        response = requests.post(

            f"{settings.FORTIGATE_URL}/api/v2/cmdb/firewall/address",

            headers=headers,

            json=payload,

            verify=False,

        )

        return response.status_code == 200
    