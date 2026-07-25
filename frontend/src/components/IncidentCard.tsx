import type { Incident } from "../types/incident";

import SeverityBadge from "./SeverityBadge";

interface Props {
    incident: Incident;
}

function IncidentCard({ incident }: Props) {
    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "15px",
                padding: "30px",
                border: "1px solid #334155",
                marginBottom: "25px",
            }}
        >
            <h2
                style={{
                    marginBottom: "25px",
                }}
            >
                🚨 Incident Information
            </h2>

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns:
                        "repeat(auto-fit,minmax(250px,1fr))",
                    gap: "20px",
                }}
            >
                <div>
                    <strong>Title</strong>
                    <p>{incident.title}</p>
                </div>

                <div>
                    <strong>Source IP</strong>
                    <p>{incident.source_ip}</p>
                </div>

                <div>
                    <strong>Status</strong>
                    <p>{incident.status}</p>
                </div>

                <div>
                    <strong>Alerts</strong>
                    <p>{incident.alerts}</p>
                </div>

                <div>
                    <strong>MITRE Technique</strong>
                    <p>{incident.mitre_technique}</p>
                </div>

                <div>
                    <strong>MITRE Name</strong>
                    <p>{incident.mitre_name}</p>
                </div>

                <div>
                    <strong>MITRE Tactic</strong>
                    <p>{incident.mitre_tactic}</p>
                </div>

                <div>
                    <strong>Severity</strong>

                    <div
                        style={{
                            marginTop: "8px",
                        }}
                    >
                        <SeverityBadge
                            severity={incident.severity}
                        />
                    </div>
                </div>
            </div>
        </div>
    );
}

export default IncidentCard;