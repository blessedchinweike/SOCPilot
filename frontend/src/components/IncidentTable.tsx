import type { Incident } from "../types/incident";

interface Props {
    incidents: Incident[];
    selectedIncident: Incident | null;
    onSelect: (incident: Incident) => void;
}

function severityColor(severity: string) {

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

function statusColor(status: string) {

    switch (status.toLowerCase()) {

        case "open":
            return "#dc2626";

        case "investigating":
            return "#2563eb";

        case "resolved":
            return "#16a34a";

        default:
            return "#64748b";

    }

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

                border: "1px solid #334155",

                overflow: "hidden",

                marginTop: "25px",
            }}
        >

            <div
                style={{
                    padding: "20px 25px",

                    borderBottom: "1px solid #334155",
                }}
            >

                <h2
                    style={{
                        margin: 0,
                    }}
                >

                    🚨 Security Incidents

                </h2>

            </div>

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

                            <th style={headerStyle}>Incident</th>

                            <th style={headerStyle}>Source IP</th>

                            <th style={headerStyle}>Severity</th>

                            <th style={headerStyle}>Status</th>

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

                                        background:
                                            selected
                                                ? "#1d4ed8"
                                                : "transparent",

                                        transition:
                                            "all .25s ease",

                                    }}

                                    onMouseEnter={(e) => {

                                        if (!selected)

                                            e.currentTarget.style.background =
                                                "#273449";

                                    }}

                                    onMouseLeave={(e) => {

                                        if (!selected)

                                            e.currentTarget.style.background =
                                                "transparent";

                                    }}

                                >

                                    <td style={cellStyle}>

                                        #{incident.incident_id}

                                    </td>

                                    <td style={cellStyle}>

                                        {incident.title}

                                    </td>

                                    <td style={cellStyle}>

                                        {incident.source_ip}

                                    </td>

                                    <td style={cellStyle}>

                                        <span
                                            style={{
                                                background:
                                                    severityColor(
                                                        incident.severity
                                                    ),

                                                color: "white",

                                                padding:
                                                    "4px 12px",

                                                borderRadius:
                                                    "20px",

                                                fontSize: "12px",

                                                fontWeight:
                                                    "bold",
                                            }}
                                        >

                                            {incident.severity}

                                        </span>

                                    </td>

                                    <td style={cellStyle}>

                                        <span
                                            style={{
                                                background:
                                                    statusColor(
                                                        incident.status
                                                    ),

                                                color: "white",

                                                padding:
                                                    "4px 12px",

                                                borderRadius:
                                                    "20px",

                                                fontSize: "12px",
                                            }}
                                        >

                                            {incident.status}

                                        </span>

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

    padding: "18px",

    textAlign: "left" as const,

    color: "#cbd5e1",

    borderBottom: "1px solid #334155",

};

const cellStyle = {

    padding: "18px",

    borderBottom: "1px solid #334155",

};

export default IncidentTable;