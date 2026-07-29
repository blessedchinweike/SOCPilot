
class WazuhNormalizer:

    @staticmethod
    def get(data, *paths):
        for path in paths:
            value = data

            try:
                for part in path.split("."):
                    value = value.get(part)
                    if value is None:
                        break

                if value is not None:
                    return value

            except Exception:
                continue

        return None

    @staticmethod
    def normalize(alert):

        return {

            # -------------------------
            # Wazuh Metadata
            # -------------------------

            "wazuh_id": WazuhNormalizer.get(
                alert,
                "id",
            ),

            "source": "Wazuh",

            "timestamp": WazuhNormalizer.get(
                alert,
                "timestamp",
            ),

            # -------------------------
            # Rule
            # -------------------------

            "rule_id": WazuhNormalizer.get(
                alert,
                "rule.id",
            ),

            "rule_level": WazuhNormalizer.get(
                alert,
                "rule.level",
            ),

            # MUST MATCH Alert MODEL
            "description": WazuhNormalizer.get(
                alert,
                "rule.description",
            ),

            # -------------------------
            # Agent
            # -------------------------

            "agent": WazuhNormalizer.get(
                alert,
                "agent.id",
            ),

            "agent_name": WazuhNormalizer.get(
                alert,
                "agent.name",
            ),

            "hostname": WazuhNormalizer.get(
                alert,
                "agent.hostname",
                "agent.name",
            ),

            # -------------------------
            # Network
            # -------------------------

            "source_ip": WazuhNormalizer.get(
                alert,
                "data.srcip",
                "srcip",
                "network.source.ip",
                "win.eventdata.IpAddress",
                "agent.ip",
            ),

            "destination_ip": WazuhNormalizer.get(
                alert,
                "data.dstip",
                "dstip",
                "network.destination.ip",
            ),

            "source_port": WazuhNormalizer.get(
                alert,
                "data.srcport",
                "srcport",
            ),

            "destination_port": WazuhNormalizer.get(
                alert,
                "data.dstport",
                "dstport",
            ),

            "protocol": WazuhNormalizer.get(
                alert,
                "data.protocol",
                "network.transport",
            ),

            # -------------------------
            # User
            # -------------------------

            "username": WazuhNormalizer.get(
                alert,
                "data.username",
                "user",
                "win.eventdata.TargetUserName",
            ),

            "domain": WazuhNormalizer.get(
                alert,
                "win.eventdata.TargetDomainName",
            ),

            "logon_type": WazuhNormalizer.get(
                alert,
                "win.eventdata.LogonType",
            ),

            # -------------------------
            # MITRE
            # -------------------------

            "mitre_id": WazuhNormalizer.get(
                alert,
                "rule.mitre.id",
            ),

            "mitre_tactic": WazuhNormalizer.get(
                alert,
                "rule.mitre.tactic",
            ),

            "mitre_technique": WazuhNormalizer.get(
                alert,
                "rule.mitre.technique",
            ),

            # -------------------------
            # Process
            # -------------------------

            "process_name": WazuhNormalizer.get(
                alert,
                "win.eventdata.Image",
                "sysmon.image",
                "data.process",
            ),

            "parent_process": WazuhNormalizer.get(
                alert,
                "win.eventdata.ParentImage",
            ),

            "command_line": WazuhNormalizer.get(
                alert,
                "win.eventdata.CommandLine",
            ),

            # -------------------------
            # File
            # -------------------------

            "file_path": WazuhNormalizer.get(
                alert,
                "syscheck.path",
                "data.file",
            ),

            "sha256": WazuhNormalizer.get(
                alert,
                "syscheck.sha256",
                "data.sha256",
            ),

            "md5": WazuhNormalizer.get(
                alert,
                "syscheck.md5",
            ),

            # -------------------------
            # Registry
            # -------------------------

            "registry_key": WazuhNormalizer.get(
                alert,
                "win.eventdata.TargetObject",
            ),

            "registry_value": WazuhNormalizer.get(
                alert,
                "win.eventdata.Details",
            ),

            # -------------------------
            # Event
            # -------------------------

            "event_id": WazuhNormalizer.get(
                alert,
                "win.system.eventID",
            ),

            # -------------------------
            # Raw
            # -------------------------

            "raw_json": str(alert),
        }