import json
import requests


class AIProvider:

    OLLAMA_URL = "http://localhost:11434/api/chat"

    MODEL = "llama3.2:3b"

    @staticmethod
    def chat(messages: list) -> str:

        payload = {
            "model": AIProvider.MODEL,
            "messages": messages,
            "stream": False,
        }

        try:

            response = requests.post(
                AIProvider.OLLAMA_URL,
                json=payload,
                timeout=300,
            )

            response.raise_for_status()

            data = response.json()

            return data["message"]["content"]

        except requests.exceptions.ConnectionError:

            raise Exception(
                "Unable to connect to Ollama."
            )

        except requests.exceptions.Timeout:

            raise Exception(
                "Ollama took too long to respond."
            )

        except Exception as e:

            raise Exception(
                f"AI Provider Error: {e}"
            )

    @staticmethod
    def stream(messages: list):

        payload = {
            "model": AIProvider.MODEL,
            "messages": messages,
            "stream": True,
        }

        response = requests.post(
            AIProvider.OLLAMA_URL,
            json=payload,
            stream=True,
            timeout=300,
        )

        response.raise_for_status()

        for line in response.iter_lines():

            if not line:
                continue

            chunk = json.loads(line.decode())

            if "message" in chunk:
                yield chunk["message"]["content"]