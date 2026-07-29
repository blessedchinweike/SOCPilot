class Playbooks:

    PLAYBOOKS = {

        "T1110": {

            "name": "SSH Brute Force",

            "priority": "High",

            "containment": [

                "Block source IP",

                "Enable temporary firewall rule",

                "Disable compromised account",

                "Collect authentication logs",

            ],

            "eradication": [

                "Reset affected passwords",

                "Verify MFA",

                "Patch exposed services",

            ],

            "recovery": [

                "Monitor authentication",

                "Remove temporary firewall rule",

                "Close incident after validation",

            ],

        },

        "T1059": {

            "name": "Command Execution",

            "priority": "Critical",

            "containment": [

                "Isolate endpoint",

                "Kill malicious process",

                "Capture memory dump",

            ],

            "eradication": [

                "Delete malware",

                "Run AV scan",

                "Patch vulnerability",

            ],

            "recovery": [

                "Reconnect endpoint",

                "Continue monitoring",

            ],

        },

        "T1078": {

            "name": "Valid Accounts",

            "priority": "Critical",

            "containment": [

                "Disable account",

                "Force password reset",

                "Revoke active sessions",

            ],

            "eradication": [

                "Investigate lateral movement",

                "Rotate credentials",

            ],

            "recovery": [

                "Re-enable account",

                "Increase monitoring",

            ],

        },

    }