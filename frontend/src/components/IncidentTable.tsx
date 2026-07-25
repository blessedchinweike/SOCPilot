import type { Incident } from "../types/incident";

interface Props {
    incidents: Incident[];
    selectedIncident: Incident | null;
    onSelect: (incident: Incident) => void;
}

function IncidentTable({
    incidents,
    selectedIncident,
    onSelect,
}: Props) {
    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "15px",
                padding: "25px",
                marginTop: "35px",
                border: "1px solid #334155",
            }}
        >
            <h2
                style={{
                    marginBottom: "20px",
                }}
            >
                🚨 Security Incidents
            </h2>

            <div
                style={{
                    overflowX: "auto",
                }}
            >
                <table
                    style={{
                        width: "100%",
                        borderCollapse: "collapse",
                    }}
                >
                    <thead>
                        <tr
                            style={{
                                background: "#0f172a",
                            }}
                        >
                            <th style={headerStyle}>ID</th>
                            <th style={headerStyle}>Title</th>
                            <th style={headerStyle}>Source IP</th>
                            <th style={headerStyle}>Severity</th>
                            <th style={headerStyle}>Alerts</th>
                            <th style={headerStyle}>MITRE</th>
                        </tr>
                    </thead>

                    <tbody>
                        {incidents.map((incident) => {
                            const selected =
                                selectedIncident?.incident_id ===
                                incident.incident_id;

                            return (
                                <tr
                                    key={incident.incident_id}
                                    onClick={() =>
                                        onSelect(incident)
                                    }
                                    style={{
                                        cursor: "pointer",
                                        background: selected
                                            ? "#1d4ed8"
                                            : "#1e293b",
                                        transition: "0.2s",
                                    }}
                                >
                                    <td style={cellStyle}>
                                        {incident.incident_id}
                                    </td>

                                    <td style={cellStyle}>
                                        {incident.title}
                                    </td>

                                    <td style={cellStyle}>
                                        {incident.source_ip}
                                    </td>

                                    <td style={cellStyle}>
                                        {incident.severity}
                                    </td>

                                    <td style={cellStyle}>
                                        {incident.alerts}
                                    </td>

                                    <td style={cellStyle}>
                                        {incident.mitre_technique}
                                    </td>
                                </tr>
                            );
                        })}
                    </tbody>
                </table>
            </div>
        </div>
    );
}

const headerStyle = {
    padding: "14px",
    textAlign: "left" as const,
    borderBottom: "1px solid #334155",
};

const cellStyle = {
    padding: "14px",
    borderBottom: "1px solid #334155",
};

export default IncidentTable;