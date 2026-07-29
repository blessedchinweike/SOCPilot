from app.ai.playbooks import Playbooks


class PlaybookEngine:

    @staticmethod
    def get_playbook(
        mitre_technique: str,
    ):

        return Playbooks.PLAYBOOKS.get(

            mitre_technique,

            {

                "name": "Generic Incident",

                "priority": "Medium",

                "containment": [

                    "Investigate incident"

                ],

                "eradication": [],

                "recovery": [],

            },

        )