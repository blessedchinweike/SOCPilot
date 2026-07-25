import type { DashboardData } from "../types/dashboard";

import StatCard from "./StatCard";
//import SeverityChart from "./charts/SeverityChart";
//import MitreChart from "./charts/MitreChart";
//import TopIPChart from "./charts/TopIPChart";
interface Props {
    data: DashboardData;
}

function Dashboard({ data }: Props) {
    return (
        <>
            {/* Header */}
            <div
                style={{
                    marginBottom: "35px",
                }}
            >
                <h1
                    style={{
                        fontSize: "36px",
                        fontWeight: "bold",
                        margin: 0,
                    }}
                >
                    🛡 SOCPilot Security Operations Center
                </h1>

                <p
                    style={{
                        marginTop: "10px",
                        color: "#94a3b8",
                        fontSize: "16px",
                    }}
                >
                    AI-powered Security Monitoring Dashboard
                </p>
            </div>

            {/* KPI Cards */}
            <div
                style={{
                    display: "grid",
                    gridTemplateColumns:
                        "repeat(auto-fit, minmax(240px, 1fr))",
                    gap: "25px",
                    marginBottom: "40px",
                }}
            >
                <StatCard
                    title="🚨 Total Alerts"
                    value={data.total_alerts}
                />

                <StatCard
                    title="🛡 Total Incidents"
                    value={data.total_incidents}
                />

                <StatCard
                    title="🔴 Critical Alerts"
                    value={data.critical_alerts}
                />

                <StatCard
                    title="🟠 High Alerts"
                    value={data.high_alerts}
                />
            </div>

            {/* Analytics Section */}
            <div
                style={{
                    background: "#1e293b",
                    borderRadius: "15px",
                    padding: "30px",
                    marginBottom: "35px",
                    border: "1px solid #334155",
                }}
            >
                <h2
                    style={{
                        marginTop: 0,
                        marginBottom: "20px",
                    }}
                >
                    📊 Security Analytics
                </h2>

                <div
                    style={{
        display: "grid",
        gridTemplateColumns: "repeat(auto-fit, minmax(500px, 1fr))",
        gap: "25px",
        marginBottom: "40px",
    }}

                >
                    <div
                        style={{
                            background: "#0f172a",
                            padding: "20px",
                            borderRadius: "10px",
                        }}
                    >
                        <h3>Severity Distribution</h3>

                        <p>Critical: {data.severity.critical}</p>

                        <p>High: {data.severity.high}</p>

                        <p>Medium: {data.severity.medium}</p>

                        <p>Low: {data.severity.low}</p>
                    </div>

                    <div
                        style={{
                            background: "#0f172a",
                            padding: "20px",
                            borderRadius: "10px",
                        }}
                    >
                        <h3>MITRE ATT&CK</h3>

                        {data.mitre.map((item) => (
                            <p key={item.technique}>
                                {item.technique} — {item.count}
                            </p>
                        ))}
                    </div>

                    <div
                        style={{
                            background: "#0f172a",
                            padding: "20px",
                            borderRadius: "10px",
                        }}
                    >
                        <h3>Top Source IPs</h3>

                        {data.top_source_ips.map((ip) => (
                            <p key={ip.ip}>
                                {ip.ip} ({ip.alerts} alerts)
                            </p>
                        ))}
                    </div>
                </div>
            </div>
        </>
    );
}

export default Dashboard;