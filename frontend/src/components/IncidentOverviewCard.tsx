import type { Incident } from "../types/incident";

interface Props {
    incident: Incident;
}

function badgeColor(value: string) {
    switch (value.toLowerCase()) {
        case "critical":
            return "#dc2626";

        case "high":
            return "#ea580c";

        case "medium":
            return "#d97706";

        case "resolved":
            return "#16a34a";

        case "investigating":
            return "#2563eb";

        case "open":
            return "#dc2626";

        default:
            return "#64748b";
    }
}

function formatDate(date: string) {
    return new Date(date).toLocaleString();
}

function IncidentOverviewCard({ incident }: Props) {
    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "15px",
                border: "1px solid #334155",
                padding: "30px",
            }}
        >
            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                }}
            >
                <div>
                    <h2 style={{ margin: 0 }}>
                        🚨 Incident #{incident.incident_id}
                    </h2>

                    <h3
                        style={{
                            marginTop: "10px",
                            color: "#38bdf8",
                        }}
                    >
                        {incident.title}
                    </h3>
                </div>

                <div
                    style={{
                        display: "flex",
                        gap: "10px",
                    }}
                >
                    <span
                        style={{
                            background: badgeColor(
                                incident.severity
                            ),
                            color: "white",
                            padding: "8px 16px",
                            borderRadius: "20px",
                            fontWeight: "bold",
                        }}
                    >
                        {incident.severity}
                    </span>

                    <span
                        style={{
                            background: badgeColor(
                                incident.status
                            ),
                            color: "white",
                            padding: "8px 16px",
                            borderRadius: "20px",
                            fontWeight: "bold",
                        }}
                    >
                        {incident.status}
                    </span>
                </div>
            </div>

            <hr
                style={{
                    border: "1px solid #334155",
                    margin: "25px 0",
                }}
            />

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns:
                        "repeat(auto-fit,minmax(220px,1fr))",
                    gap: "20px",
                }}
            >
                <Info
                    label="Confidence"
                    value={`${incident.confidence}%`}
                />

                <Info
                    label="MITRE Technique"
                    value={incident.mitre_technique}
                />

                <Info
                    label="Source IP"
                    value={incident.source_ip}
                />

                <Info
                    label="Hostname"
                    value={incident.hostname}
                />

                <Info
                    label="Username"
                    value={incident.username}
                />

                <Info
                    label="Alerts"
                    value={incident.alerts}
                />

                <Info
                    label="First Seen"
                    value={formatDate(
                        incident.first_seen
                    )}
                />

                <Info
                    label="Last Seen"
                    value={formatDate(
                        incident.last_seen
                    )}
                />
            </div>
        </div>
    );
}

interface InfoProps {
    label: string;
    value: string | number;
}

function Info({ label, value }: InfoProps) {
    return (
        <div
            style={{
                background: "#0f172a",
                padding: "18px",
                borderRadius: "12px",
            }}
        >
            <div
                style={{
                    color: "#94a3b8",
                    fontSize: "13px",
                    marginBottom: "6px",
                }}
            >
                {label}
            </div>

            <div
                style={{
                    fontWeight: "bold",
                    fontSize: "17px",
                }}
            >
                {value}
            </div>
        </div>
    );
}

export default IncidentOverviewCard;