from app.ai.provider import AIProvider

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

response = AIProvider.chat(messages)

print(response)