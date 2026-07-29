import type { Incident } from "../types/incident";

interface Props {
    incident: Incident;
}

function badgeColor(severity: string) {
    switch (severity.toLowerCase()) {
        case "critical":
            return "#dc2626";

        case "high":
            return "#ea580c";

        case "medium":
            return "#d97706";

        default:
            return "#16a34a";
    }
}

function IncidentCard({ incident }: Props) {
    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "15px",
                border: "1px solid #334155",
                padding: "25px",
            }}
        >
            <h2
                style={{
                    marginTop: 0,
                    marginBottom: 20,
                }}
            >
                🚨 Incident Overview
            </h2>

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns: "1fr 1fr",
                    gap: "18px",
                }}
            >
                <div>
                    <strong>ID</strong>
                    <p>#{incident.incident_id}</p>
                </div>

                <div>
                    <strong>Status</strong>
                    <p>{incident.status}</p>
                </div>

                <div>
                    <strong>Source IP</strong>
                    <p>{incident.source_ip}</p>
                </div>

                <div>
                    <strong>MITRE</strong>
                    <p>{incident.mitre_technique}</p>
                </div>

                <div
                    style={{
                        gridColumn: "1 / span 2",
                    }}
                >
                    <strong>Severity</strong>

                    <div
                        style={{
                            marginTop: 10,
                            display: "inline-block",
                            background: badgeColor(
                                incident.severity
                            ),
                            color: "white",
                            padding: "6px 14px",
                            borderRadius: "25px",
                            fontWeight: "bold",
                        }}
                    >
                        {incident.severity}
                    </div>
                </div>
            </div>
        </div>
    );
}

export default IncidentCard;