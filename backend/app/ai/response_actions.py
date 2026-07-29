class ResponseActions:

    @staticmethod
    def block_ip(ip: str):

        return {
            "action": "Block IP",
            "status": "Pending",
            "message": f"Firewall block prepared for {ip}.",
        }

    @staticmethod
    def isolate_host(host: str):

        return {
            "action": "Isolate Host",
            "status": "Pending",
            "message": f"Isolation prepared for {host}.",
        }

    @staticmethod
    def disable_user(username: str):

        return {
            "action": "Disable User",
            "status": "Pending",
            "message": f"Account {username} scheduled for disable.",
        }

    @staticmethod
    def create_ticket(title: str):

        return {
            "action": "Create Ticket",
            "status": "Pending",
            "message": f"Ticket created for '{title}'.",
        }

    @staticmethod
    def notify_soc(message: str):

        return {
            "action": "Notify SOC",
            "status": "Sent",
            "message": message,
        }