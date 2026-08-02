import requests

from app.core.config import settings


class EmbeddingService:

    @staticmethod
    def embed(text: str):

        response = requests.post(
            f"{settings.OLLAMA_HOST}/api/embed",
            json={
                "model": settings.OLLAMA_EMBEDDING_MODEL,
                "input": text,
            },
            timeout=120,
        )

        response.raise_for_status()

        data = response.json()

        return data["embeddings"][0]