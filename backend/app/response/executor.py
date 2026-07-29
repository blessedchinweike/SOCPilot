from app.response.playbooks import PLAYBOOKS


class ResponseExecutor:

    @staticmethod
    def execute(action, incident):

        print(f"[SOCPilot] Executing: {action.name}")

        return {
            "action": action.name,
            "status": "success",
            "message": f"{action.name} executed successfully."
        }