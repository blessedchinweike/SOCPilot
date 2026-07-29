from collections import defaultdict
from datetime import datetime


class ConversationMemory:

    """
    Temporary in-memory conversation storage.

    Each incident maintains its own chat history.

    This can later be replaced with Redis
    or PostgreSQL without changing AIService.
    """

    MAX_HISTORY = 20

    _memory = defaultdict(list)

    @classmethod
    def add_user(
        cls,
        incident_id: int,
        message: str,
    ):

        cls._memory[incident_id].append(
            {
                "role": "user",
                "content": message,
                "time": datetime.utcnow().isoformat(),
            }
        )

        cls._trim(
            incident_id
        )

    @classmethod
    def add_assistant(
        cls,
        incident_id: int,
        message: str,
    ):

        cls._memory[incident_id].append(
            {
                "role": "assistant",
                "content": message,
                "time": datetime.utcnow().isoformat(),
            }
        )

        cls._trim(
            incident_id
        )

    @classmethod
    def history(
        cls,
        incident_id: int,
    ):

        history = cls._memory.get(
            incident_id,
            [],
        )

        return [
            {
                "role": item["role"],
                "content": item["content"],
            }
            for item in history
        ]

    @classmethod
    def clear(
        cls,
        incident_id: int,
    ):

        cls._memory.pop(
            incident_id,
            None,
        )

    @classmethod
    def clear_all(
        cls,
    ):

        cls._memory.clear()

    @classmethod
    def size(
        cls,
        incident_id: int,
    ):

        return len(
            cls._memory.get(
                incident_id,
                [],
            )
        )

    @classmethod
    def _trim(
        cls,
        incident_id: int,
    ):

        history = cls._memory.get(
            incident_id,
            [],
        )

        if len(history) > cls.MAX_HISTORY:

            cls._memory[
                incident_id
            ] = history[
                -cls.MAX_HISTORY :
            ]