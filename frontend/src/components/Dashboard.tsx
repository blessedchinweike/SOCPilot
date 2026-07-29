import type { DashboardData } from "../types/dashboard";

import StatCard from "./StatCard";

import SeverityChart from "./charts/SeverityChart";
import MitreChart from "./charts/MitreChart";
import TopIPsChart from "./charts/TopIPChart";

interface Props {
    data: DashboardData;
}

function Dashboard({ data }: Props) {
    return (
        <>
            {/* KPI Cards */}

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns:
                        "repeat(auto-fit,minmax(240px,1fr))",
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

            {/* Charts */}

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns:
                        "repeat(auto-fit,minmax(380px,1fr))",
                    gap: "25px",
                }}
            >
                {/* Severity */}

                <div
                    style={{
                        background: "#1e293b",
                        borderRadius: "15px",
                        padding: "25px",
                        border: "1px solid #334155",
                    }}
                >
                    <h2
                        style={{
                            marginTop: 0,
                            marginBottom: "20px",
                        }}
                    >
                        🚨 Severity Distribution
                    </h2>

                    <SeverityChart
                        severity={data.severity}
                    />
                </div>

                {/* MITRE */}

                <div
                    style={{
                        background: "#1e293b",
                        borderRadius: "15px",
                        padding: "25px",
                        border: "1px solid #334155",
                    }}
                >
                    <h2
                        style={{
                            marginTop: 0,
                            marginBottom: "20px",
                        }}
                    >
                        🎯 MITRE ATT&CK Techniques
                    </h2>

                    <MitreChart
                        mitre={data.mitre}
                    />
                </div>

                {/* Source IPs */}

                <div
                    style={{
                        background: "#1e293b",
                        borderRadius: "15px",
                        padding: "25px",
                        border: "1px solid #334155",
                        gridColumn: "1 / -1",
                    }}
                >
                    <h2
                        style={{
                            marginTop: 0,
                            marginBottom: "20px",
                        }}
                    >
                        🌍 Top Source IPs
                    </h2>

                    <TopIPsChart
                        ips={data.top_source_ips}
                    />
                </div>
            </div>
        </>
    );
}

export default Dashboard;