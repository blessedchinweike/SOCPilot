import requests

from app.core.config import settings


class WazuhResponse:

    @staticmethod
    def isolate(agent_id):

        response = requests.put(

            f"{settings.WAZUH_API}/active-response",

            auth=(
                settings.WAZUH_USER,
                settings.WAZUH_PASSWORD,
            ),

            json={

                "agents_list": [

                    agent_id

                ],

                "command":

                "disable-account",

            },

            verify=False,

        )

        return response.ok