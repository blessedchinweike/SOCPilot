from app.ai.ollama import Ollama

messages = [
    {
        "role": "system",
        "content": "You are a cybersecurity analyst."
    },
    {
        "role": "user",
        "content": "Reply with exactly: Hello SOCPilot"
    }
]

print("Sending request...")

response = Ollama.chat(messages)

print(response)