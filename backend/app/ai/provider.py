import json
import requests

from app.core.config import settings


class AIProvider:

    @staticmethod
    def generate(
        prompt: str,
        history=None,
    ) -> str:

        messages = history[:] if history else []

        messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        response = requests.post(
            f"{settings.OLLAMA_HOST}/api/chat",
            json={
                "model": settings.OLLAMA_MODEL,
                "messages": messages,
                "stream": False,
            },
            timeout=300,
        )

        response.raise_for_status()

        return response.json()["message"]["content"]

    @staticmethod
    def generate_json(
        prompt: str,
        history=None,
    ):

        response = AIProvider.generate(
            prompt,
            history,
        )

        try:

            start = response.find("{")
            end = response.rfind("}")

            if start != -1 and end != -1:
                response = response[start:end + 1]

            return json.loads(response)

        except Exception:

            return {
                "risk": "Unknown",
                "confidence": 50,
                "summary": response,
                "impact": "",
                "recommendations": [],
            }

    @staticmethod
    def stream(
        prompt: str,
        history=None,
    ):

        messages = history[:] if history else []

        messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        with requests.post(
            f"{settings.OLLAMA_HOST}/api/chat",
            json={
                "model": settings.OLLAMA_MODEL,
                "messages": messages,
                "stream": True,
            },
            stream=True,
            timeout=300,
        ) as response:

            response.raise_for_status()

            for line in response.iter_lines():

                if not line:
                    continue

                try:

                    chunk = json.loads(
                        line.decode("utf-8")
                    )

                    if "message" in chunk:

                        token = chunk["message"].get(
                            "content",
                            "",
                        )

                        if token:
                            yield token

                    if chunk.get("done"):
                        break

                except json.JSONDecodeError:
                    continue

                except Exception as e:
                    yield f"\n\n[SOCPilot Error: {e}]"
                    break