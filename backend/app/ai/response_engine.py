from app.ai.response_actions import ResponseActions


class ResponseEngine:

    @staticmethod
    def execute(playbook, incident):

        results = []

        for action in playbook["containment"]:

            if action == "Block source IP":

                results.append(
                    ResponseActions.block_ip(
                        incident.source_ip
                    )
                )

            elif action == "Isolate endpoint":

                results.append(
                    ResponseActions.isolate_host(
                        incident.source_ip
                    )
                )

            elif action == "Disable compromised account":

                results.append(
                    ResponseActions.disable_user(
                        "unknown"
                    )
                )

            else:

                results.append(
                    {
                        "action": action,
                        "status": "Manual",
                        "message": action,
                    }
                )

        return results