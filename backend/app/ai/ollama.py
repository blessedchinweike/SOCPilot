import json
import logging
import requests

from app.core.config import settings


logger = logging.getLogger(__name__)


class Ollama:

    CHAT_URL = f"{settings.OLLAMA_HOST}/api/chat"
    EMBEDDING_URL = f"{settings.OLLAMA_HOST}/api/embeddings"

    MODEL = settings.OLLAMA_MODEL
    EMBEDDING_MODEL = settings.OLLAMA_EMBEDDING_MODEL

    TIMEOUT = 300

    @classmethod
    def generate_json(
        cls,
        system_prompt: str,
        user_prompt: str,
    ) -> dict:

        try:

            response = requests.post(
                cls.CHAT_URL,
                json={
                    "model": cls.MODEL,
                    "messages": [
                        {
                            "role": "system",
                            "content": system_prompt,
                        },
                        {
                            "role": "user",
                            "content": user_prompt,
                        },
                    ],
                    "stream": False,
                    "format": "json",
                },
                timeout=cls.TIMEOUT,
            )

            response.raise_for_status()

            content = (
                response.json()
                .get("message", {})
                .get("content", "")
                .strip()
            )

            if not content:
                raise Exception("Empty response returned by Ollama.")

            return json.loads(content)

        except Exception as e:

            logger.exception("Ollama JSON generation failed.")

            return {
                "executive_summary": "",
                "technical_summary": "",
                "root_cause": "",
                "attack_story": "",
                "attack_chain": [],
                "mitre_analysis": [],
                "ioc_summary": [],
                "affected_assets": [],
                "business_impact": "",
                "severity": "Unknown",
                "confidence": 0,
                "recommendations": [],
                "containment": [],
                "eradication": [],
                "recovery": [],
                "lessons_learned": "",
                "error": str(e),
            }

    @classmethod
    def generate_text(
        cls,
        system_prompt: str,
        user_prompt: str,
    ) -> str:

        try:

            response = requests.post(
                cls.CHAT_URL,
                json={
                    "model": cls.MODEL,
                    "messages": [
                        {
                            "role": "system",
                            "content": system_prompt,
                        },
                        {
                            "role": "user",
                            "content": user_prompt,
                        },
                    ],
                    "stream": False,
                },
                timeout=cls.TIMEOUT,
            )

            response.raise_for_status()

            return (
                response.json()
                .get("message", {})
                .get("content", "")
                .strip()
            )

        except Exception as e:

            logger.exception("Ollama text generation failed.")

            return f"Ollama Error: {e}"

    @classmethod
    def chat_messages(
        cls,
        messages: list,
    ) -> str:

        try:

            response = requests.post(
                cls.CHAT_URL,
                json={
                    "model": cls.MODEL,
                    "messages": messages,
                    "stream": False,
                },
                timeout=cls.TIMEOUT,
            )

            response.raise_for_status()

            return (
                response.json()
                .get("message", {})
                .get("content", "")
                .strip()
            )

        except Exception as e:

            logger.exception("Ollama multi-message chat failed.")

            return f"Ollama Error: {e}"

    @classmethod
    def chat(
        cls,
        prompt: str,
    ) -> str:

        return cls.generate_text(
            system_prompt="""
You are SOCPilot.

You are a Senior Security Operations Center (SOC) analyst.

You assist analysts with:
- Incident investigations
- Threat hunting
- MITRE ATT&CK
- Malware analysis
- IOC analysis
- Detection engineering
- Digital forensics

Always answer professionally and concisely.
""",
            user_prompt=prompt,
        )

    @classmethod
    def embed(
        cls,
        text: str,
    ) -> list[float]:

        try:

            response = requests.post(
                cls.EMBEDDING_URL,
                json={
                    "model": cls.EMBEDDING_MODEL,
                    "prompt": text,
                },
                timeout=cls.TIMEOUT,
            )

            response.raise_for_status()

            embedding = response.json().get("embedding")

            if embedding is None:
                raise Exception("Embedding not returned by Ollama.")

            return embedding

        except Exception as e:

            logger.exception("Embedding generation failed.")

            raise Exception(
                f"Ollama embedding error: {e}"
            )

    @classmethod
    def chat_stream(
        cls,
        messages: list,
    ):

        try:
            response = requests.post(
                cls.CHAT_URL,
                json={
                    "model": cls.MODEL,
                    "messages": messages,
                    "stream": True,
                },
                stream=True,
                timeout=cls.TIMEOUT,
            )

            response.raise_for_status()

            for line in response.iter_lines():

                if not line:
                    continue

                data = json.loads(line)

                if "message" in data:
                    yield data["message"].get(
                        "content",
                        "",
                    )

        except Exception as e:
            logger.exception("Ollama chat streaming failed.")
            yield f"Ollama Error: {e}"