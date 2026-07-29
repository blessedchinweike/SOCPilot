from app.websocket.manager import manager


class LiveEvents:

    @staticmethod
    async def new_incident(title: str):

        await manager.broadcast(
            {
                "type": "new_incident",
                "title": title,
            }
        )

    @staticmethod
    async def dashboard_refresh():

        await manager.broadcast(
            {
                "type": "refresh_dashboard",
            }
        )

    @staticmethod
    async def new_alert(message: str):

        await manager.broadcast(
            {
                "type": "new_alert",
                "message": message,
            }
        )