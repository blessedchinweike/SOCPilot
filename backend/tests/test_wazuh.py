from app.services.wazuh_service import WazuhService

service = WazuhService()

try:
    alerts = service.latest_alerts(5)

    print(f"\nConnected successfully!")
    print(f"Retrieved {len(alerts)} alerts.\n")

    if alerts:
        first = alerts[0]

        print("First alert:")
        print("-" * 50)
        print(f"Rule: {first.get('rule', {}).get('description')}")
        print(f"Level: {first.get('rule', {}).get('level')}")
        print(f"Agent: {first.get('agent', {}).get('name')}")
        print(f"Time: {first.get('@timestamp')}")
        print("-" * 50)

except Exception as e:
    print("Connection failed:")
    print(e)