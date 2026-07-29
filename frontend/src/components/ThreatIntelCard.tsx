import type { ThreatIntel } from "../types/threatsIntel";

interface Props {
    intel: ThreatIntel;
}

function reputationColor(rep: string) {

    switch (rep.toLowerCase()) {

        case "malicious":
            return "#ef4444";

        case "suspicious":
            return "#f97316";

        case "unknown":
            return "#eab308";

        default:
            return "#22c55e";

    }

}

function abuseColor(score: number) {

    if (score >= 75) return "#ef4444";

    if (score >= 40) return "#f97316";

    return "#22c55e";

}

function ThreatIntelCard({ intel }: Props) {

    return (

        <div
            style={{
                background:
                    "linear-gradient(145deg,#1e293b,#111827)",

                borderRadius: "18px",

                padding: "28px",

                border: "1px solid #334155",

                boxShadow:
                    "0 12px 30px rgba(0,0,0,.35)",
            }}
        >

            <h2
                style={{
                    marginTop: 0,
                    color: "white",
                    marginBottom: "25px",
                }}
            >
                🌍 Threat Intelligence
            </h2>

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns: "1fr 1fr",
                    gap: "18px",
                    marginBottom: "28px",
                }}
            >

                <div
                    style={{
                        background: "#0f172a",
                        borderRadius: "14px",
                        padding: "16px",
                    }}
                >

                    <div
                        style={{
                            color: "#94a3b8",
                            fontSize: "13px",
                        }}
                    >
                        IP Address
                    </div>

                    <div
                        style={{
                            color: "#38bdf8",
                            fontWeight: "bold",
                            marginTop: "8px",
                        }}
                    >
                        {intel.ip}
                    </div>

                </div>

                <div
                    style={{
                        background: "#0f172a",
                        borderRadius: "14px",
                        padding: "16px",
                    }}
                >

                    <div
                        style={{
                            color: "#94a3b8",
                            fontSize: "13px",
                        }}
                    >
                        Reputation
                    </div>

                    <div
                        style={{
                            marginTop: "10px",
                        }}
                    >

                        <span
                            style={{
                                background:
                                    reputationColor(
                                        intel.reputation
                                    ),

                                color: "white",

                                padding:
                                    "6px 16px",

                                borderRadius:
                                    "999px",

                                fontWeight: 700,
                            }}
                        >
                            {intel.reputation}
                        </span>

                    </div>

                </div>

            </div>

            <div
                style={{
                    display: "flex",
                    flexDirection: "column",
                    gap: "16px",
                    color: "#cbd5e1",
                }}
            >

                <div>
                    <strong>🌍 Location</strong>

                    <div
                        style={{
                            marginTop: "6px",
                        }}
                    >
                        {intel.city}, {intel.country}
                    </div>
                </div>

                <div>
                    <strong>🏢 Organization</strong>

                    <div
                        style={{
                            marginTop: "6px",
                        }}
                    >
                        {intel.organization}
                    </div>
                </div>

                <div>
                    <strong>📡 ASN</strong>

                    <div
                        style={{
                            marginTop: "6px",
                        }}
                    >
                        {intel.asn}
                    </div>
                </div>

                <div>

                    <strong>
                        🚨 Abuse Score
                    </strong>

                    <div
                        style={{
                            marginTop: "12px",

                            background: "#0f172a",

                            height: "14px",

                            borderRadius: "999px",

                            overflow: "hidden",
                        }}
                    >

                        <div
                            style={{
                                width:
                                    `${intel.abuse_score}%`,

                                height: "100%",

                                background:
                                    abuseColor(
                                        intel.abuse_score
                                    ),

                                transition:
                                    ".8s",
                            }}
                        />

                    </div>

                    <div
                        style={{
                            marginTop: "8px",

                            color:
                                abuseColor(
                                    intel.abuse_score
                                ),

                            fontWeight: 700,
                        }}
                    >
                        {intel.abuse_score}/100
                    </div>

                </div>

                <div
                    style={{
                        display: "flex",
                        gap: "10px",
                        flexWrap: "wrap",
                    }}
                >

                    <span
                        style={{
                            padding:
                                "6px 12px",

                            borderRadius:
                                "999px",

                            background:
                                intel.vpn
                                    ? "#22c55e"
                                    : "#334155",

                            color: "white",
                        }}
                    >
                        VPN
                    </span>

                    <span
                        style={{
                            padding:
                                "6px 12px",

                            borderRadius:
                                "999px",

                            background:
                                intel.tor
                                    ? "#ef4444"
                                    : "#334155",

                            color: "white",
                        }}
                    >
                        TOR
                    </span>

                    <span
                        style={{
                            padding:
                                "6px 12px",

                            borderRadius:
                                "999px",

                            background:
                                intel.blacklisted
                                    ? "#ef4444"
                                    : "#22c55e",

                            color: "white",
                        }}
                    >
                        {intel.blacklisted
                            ? "Blacklisted"
                            : "Clean"}
                    </span>

                </div>

                <div>

                    <strong>
                        🔓 Open Ports
                    </strong>

                    <div
                        style={{
                            display: "flex",
                            flexWrap: "wrap",
                            gap: "10px",
                            marginTop: "12px",
                        }}
                    >

                        {intel.open_ports.map(
                            port => (

                                <span
                                    key={port}
                                    style={{
                                        background:
                                            "#0f172a",

                                        padding:
                                            "8px 14px",

                                        borderRadius:
                                            "999px",

                                        border:
                                            "1px solid #334155",

                                        color:
                                            "#38bdf8",

                                        fontWeight:
                                            "bold",
                                    }}
                                >
                                    {port}
                                </span>

                            )
                        )}

                    </div>

                </div>

            </div>

        </div>

    );

}

export default ThreatIntelCard;