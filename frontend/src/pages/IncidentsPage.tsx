import { useEffect, useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";

import { IncidentService } from "../services/incidentService";

export default function IncidentQueuePage() {

    const navigate = useNavigate();

    const [incidents, setIncidents] = useState<any[]>([]);

    const [search, setSearch] = useState("");

    const [severityFilter, setSeverityFilter] = useState("ALL");

    const [statusFilter, setStatusFilter] = useState("ALL");

    const [refreshing, setRefreshing] = useState(false);

    const [lastRefresh, setLastRefresh] = useState("");

    useEffect(() => {

        loadIncidents();

    }, []);

    async function loadIncidents() {

        try {

            setRefreshing(true);

            const data = await IncidentService.getAll();

            data.sort((a: any, b: any) => {

                const priority: any = {

                    Critical: 1,

                    High: 2,

                    Medium: 3,

                    Low: 4,

                };

                return priority[a.severity] - priority[b.severity];

            });

            setIncidents([...data]);

        } catch (err) {

            console.error(err);

        } finally {

            setLastRefresh(new Date().toLocaleString());
            setRefreshing(false);

        }

    }

    const filtered = useMemo(() => {

        return incidents.filter((incident: any) => {

            const keyword =
                search.toLowerCase();

            const matchSearch =

                incident.title?.toLowerCase().includes(keyword) ||

                incident.source_ip?.toLowerCase().includes(keyword) ||

                incident.mitre_technique?.toLowerCase().includes(keyword);

            const matchSeverity =

                severityFilter === "ALL" ||

                incident.severity === severityFilter;

            const matchStatus =

                statusFilter === "ALL" ||

                incident.status === statusFilter;

            return matchSearch && matchSeverity && matchStatus;

        });

    }, [incidents, search, severityFilter, statusFilter]);

    const criticalCount =
        incidents.filter((i: any) => i.severity === "Critical").length;

    const openCount =
        incidents.filter((i: any) => i.status === "Open").length;

    const investigatingCount =
        incidents.filter((i: any) => i.status === "Investigating").length;

    const closedCount =
        incidents.filter((i: any) => i.status === "Closed").length;

    return (

        <div
            style={{
                padding: "30px",
            }}
        >

            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                    marginBottom: "30px",
                }}
            >

                <div>

                    <h1
                        style={{
                            margin: 0,
                        }}
                    >

                        Incident Queue

                    </h1>

                    <p
                        style={{
                            color: "#94a3b8",
                            marginTop: 8,
                        }}
                    >

                        AI Prioritized Security Incidents

                    </p>

                </div>

                <button

                    onClick={loadIncidents}
                    disabled={refreshing}

                    style={{

                        padding: "10px 18px",

                        borderRadius: "10px",

                        border: "none",

                        background: "#2563eb",

                        color: "white",

                        cursor: "pointer",

                        fontWeight: "bold",

                    }}

                >

                     {refreshing ? "Refreshing..." : "Refresh"}

                </button>

            </div>

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns: "repeat(4,1fr)",
                    gap: "20px",
                    marginBottom: "30px",
                }}
            >

                <SummaryCard
                    title="Critical"
                    value={criticalCount}
                    color="#ef4444"
                />

                <SummaryCard
                    title="Open"
                    value={openCount}
                    color="#3b82f6"
                />

                <SummaryCard
                    title="Investigating"
                    value={investigatingCount}
                    color="#f59e0b"
                />

                <SummaryCard
                    title="Closed"
                    value={closedCount}
                    color="#22c55e"
                />

            </div>

            <div
                style={{
                    display: "flex",
                    gap: "15px",
                    marginBottom: "25px",
                }}
            >

                <input

                    value={search}

                    onChange={(e) =>
                        setSearch(e.target.value)
                    }

                    placeholder="Search incidents..."

                    style={{

                        flex: 1,

                        padding: "14px",

                        borderRadius: "10px",

                        background: "#111827",

                        color: "white",

                        border: "1px solid #334155",

                    }}

                />

                <select

                    value={severityFilter}

                    onChange={(e) =>
                        setSeverityFilter(e.target.value)
                    }

                    style={selectStyle}

                >

                    <option>ALL</option>

                    <option>Critical</option>

                    <option>High</option>

                    <option>Medium</option>

                    <option>Low</option>

                </select>

                <select

                    value={statusFilter}

                    onChange={(e) =>
                        setStatusFilter(e.target.value)
                    }

                    style={selectStyle}

                >

                    <option>ALL</option>

                    <option>Open</option>

                    <option>Investigating</option>

                    <option>Contained</option>

                    <option>Closed</option>

                </select>

            </div>

                        <div

                style={{

                    background:"#111827",

                    border:"1px solid #1f2937",

                    borderRadius:"16px",

                    overflow:"hidden",

                }}

            >

                <table

                    style={{

                        width:"100%",

                        borderCollapse:"collapse",

                    }}

                >

                    <thead

                        style={{

                            background:"#0f172a",

                        }}

                    >

                        <tr>

                            <Th>ID</Th>

                            <Th>Severity</Th>

                            <Th>Incident</Th>

                            <Th>Source</Th>

                            <Th>MITRE</Th>

                            <Th>Status</Th>

                            <Th>Confidence</Th>

                        </tr>

                    </thead>

                    <tbody>

                        {

                            filtered.map((incident:any)=>(

                                <tr

                                    key={incident.id}

                                    onClick={()=>

                                        navigate(

                                            `/investigation/${incident.id}`

                                        )

                                    }

                                    style={{

                                        cursor:"pointer",

                                        transition:"0.2s",

                                        borderBottom:"1px solid #1f2937",

                                    }}

                                >

                                    <Td>

                                        #{incident.id}

                                    </Td>

                                    <Td>

                                        <SeverityBadge

                                            severity={incident.severity}

                                        />

                                    </Td>

                                    <Td>

                                        <div

                                            style={{

                                                fontWeight:700,

                                                color:"white",

                                            }}

                                        >

                                            {incident.title}

                                        </div>

                                    </Td>

                                    <Td>

                                        {incident.source_ip}

                                    </Td>

                                    <Td>

                                        {incident.mitre_technique}

                                    </Td>

                                    <Td>

                                        <StatusBadge

                                            status={incident.status}

                                        />

                                    </Td>

                                    <Td>

                                        <ConfidenceBar

                                            confidence={incident.confidence}
                                            lastRefresh={lastRefresh}

                                        />

                                    </Td>

                                </tr>

                            ))

                        }

                    </tbody>

                </table>

            </div>

        </div>

    );

}

const selectStyle:any={

    padding:"12px",

    background:"#111827",

    color:"white",

    border:"1px solid #334155",

    borderRadius:"10px",

};

function SummaryCard({

    title,

    value,

    color,

}:any){

    return(

        <div

            style={{

                background:"#111827",

                border:"1px solid #1f2937",

                borderRadius:"16px",

                padding:"22px",

            }}

        >

            <div

                style={{

                    color:"#94a3b8",

                }}

            >

                {title}

            </div>

            <div

                style={{

                    fontSize:"34px",

                    fontWeight:700,

                    color,

                    marginTop:"8px",

                }}

            >

                {value}

            </div>

        </div>

    );

}

function Th({

    children,

}:any){

    return(

        <th

            style={{

                padding:"18px",

                color:"#94a3b8",

                textAlign:"left",

                fontWeight:600,

            }}

        >

            {children}

        </th>

    );

}

function Td({

    children,

}:any){

    return(

        <td

            style={{

                padding:"18px",

                color:"#e5e7eb",

            }}

        >

            {children}

        </td>

    );

}
function SeverityBadge({

    severity,

}: any) {

    const colors: any = {

        Critical: "#ef4444",

        High: "#f97316",

        Medium: "#eab308",

        Low: "#22c55e",

    };

    return (

        <span

            style={{

                background: colors[severity] + "22",

                color: colors[severity],

                padding: "6px 14px",

                borderRadius: "999px",

                fontWeight: 700,

                fontSize: "13px",

                border: `1px solid ${colors[severity]}`,

            }}

        >

            {severity}

        </span>

    );

}

function StatusBadge({

    status,

}: any) {

    const colors: any = {

        Open: "#ef4444",

        Investigating: "#3b82f6",

        Contained: "#f59e0b",

        Closed: "#22c55e",

    };

    return (

        <span

            style={{

                background: colors[status] + "22",

                color: colors[status],

                padding: "6px 14px",

                borderRadius: "999px",

                fontWeight: 600,

                fontSize: "13px",

            }}

        >

            {status}

        </span>

    );

}

function ConfidenceBar({

    confidence,
    lastRefresh,

}: any) {

    return (

        <div

            style={{

                width: 140,

            }}

        >

            <div

                style={{

                    display: "flex",

                    justifyContent: "space-between",

                    marginBottom: "6px",

                    fontSize: "12px",

                }}

            >

                <span>{confidence}%</span>

            </div>

            <div

                style={{

                    height: "8px",

                    background: "#1f2937",

                    borderRadius: "999px",

                    overflow: "hidden",

                }}

            >

                <div

                    style={{

                        width: `${confidence}%`,

                        height: "100%",

                        background:
                            confidence >= 90
                                ? "#22c55e"
                                : confidence >= 70
                                ? "#3b82f6"
                                : confidence >= 50
                                ? "#f59e0b"
                                : "#ef4444",

                        transition: "width .4s ease",

                    }}

                />

            </div>

            <p style={{ color: "#94a3b8", marginTop: "20px" }}>

                Last Refresh: {lastRefresh}

            </p>

        </div>

    );

}