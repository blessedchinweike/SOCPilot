import subprocess


class WindowsFirewall:

    @staticmethod
    def block_ip(ip):

        command = [

            "netsh",

            "advfirewall",

            "firewall",

            "add",

            "rule",

            f"name=SOCPilot-{ip}",

            "dir=in",

            "action=block",

            f"remoteip={ip}",

        ]

        try:

            subprocess.run(
                command,
                check=True,
            )

            return True

        except Exception:

            return False