from typing import Any


class EvidenceService:

    @staticmethod
    def collect(incident: Any) -> dict:

        return {

            "hostname": getattr(
                incident,
                "hostname",
                "Unknown",
            ),

            "username": getattr(
                incident,
                "username",
                "Unknown",
            ),

            "source_ip": getattr(
                incident,
                "source_ip",
                "Unknown",
            ),

            "destination_ip": getattr(
                incident,
                "destination_ip",
                "Unknown",
            ),

            "process": getattr(
                incident,
                "process",
                "powershell.exe",
            ),

            "parent_process": getattr(
                incident,
                "parent_process",
                "explorer.exe",
            ),

            "command": getattr(
                incident,
                "command",
                "Unknown",
            ),

            "filename": getattr(
                incident,
                "filename",
                "Unknown",
            ),

            "file_hash": getattr(
                incident,
                "file_hash",
                "Unknown",
            ),

            "registry_key": getattr(
                incident,
                "registry_key",
                "N/A",
            ),

            "service": getattr(
                incident,
                "service",
                "N/A",
            ),

        }