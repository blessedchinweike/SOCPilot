import subprocess


class LinuxFirewall:

    @staticmethod
    def block_ip(ip):

        try:

            subprocess.run(
                [
                    "iptables",
                    "-A",
                    "INPUT",
                    "-s",
                    ip,
                    "-j",
                    "DROP",
                ],
                check=True,
            )

            return True

        except Exception:

            return False