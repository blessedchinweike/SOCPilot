from app.response.models import ResponseAction


PLAYBOOKS = {

    "Brute Force": [

        ResponseAction(
            "Block Source IP",
            "Block the attacking IP on the firewall.",
        ),

        ResponseAction(
            "Disable User",
            "Temporarily disable the affected account.",
        ),

        ResponseAction(
            "Reset Password",
            "Force password reset.",
        ),

        ResponseAction(
            "Notify SOC",
            "Notify SOC analysts.",
        ),

    ],

    "Malware": [

        ResponseAction(
            "Isolate Endpoint",
            "Disconnect endpoint from network.",
        ),

        ResponseAction(
            "Kill Process",
            "Terminate malicious process.",
        ),

        ResponseAction(
            "Collect Evidence",
            "Collect forensic artifacts.",
        ),

    ],

    "Privilege Escalation": [

        ResponseAction(
            "Lock Account",
            "Lock compromised account.",
        ),

        ResponseAction(
            "Collect Logs",
            "Collect authentication logs.",
        ),

        ResponseAction(
            "Notify SOC",
            "Escalate incident.",
        ),

    ],
}