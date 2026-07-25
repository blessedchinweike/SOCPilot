import type { ThreatIntel } from "../types/threatsIntel";

interface Props {
    intel: ThreatIntel;
}

function ThreatIntelCard({ intel }: Props) {
    return (
        <div
            style={{
                background: "#1e293b",
                padding: "25px",
                borderRadius: "15px",
                border: "1px solid #334155",
                color: "white",
            }}
        >
            <h2
                style={{
                    marginBottom: "25px",
                }}
            >
                🌍 Threat Intelligence
            </h2>

            <table
                style={{
                    width: "100%",
                    borderSpacing: "0 12px",
                }}
            >
                <tbody>
                    <tr>
                        <td><strong>IP</strong></td>
                        <td>{intel.ip}</td>
                    </tr>

                    <tr>
                        <td><strong>Country</strong></td>
                        <td>🇳🇬 {intel.country}</td>
                    </tr>

                    <tr>
                        <td><strong>City</strong></td>
                        <td>{intel.city}</td>
                    </tr>

                    <tr>
                        <td><strong>Organization</strong></td>
                        <td>{intel.organization}</td>
                    </tr>

                    <tr>
                        <td><strong>ASN</strong></td>
                        <td>{intel.asn}</td>
                    </tr>

                    <tr>
                        <td><strong>Reputation</strong></td>
                        <td>{intel.reputation}</td>
                    </tr>

                    <tr>
                        <td><strong>VPN</strong></td>
                        <td>{intel.vpn ? "✅ Yes" : "❌ No"}</td>
                    </tr>

                    <tr>
                        <td><strong>TOR</strong></td>
                        <td>{intel.tor ? "✅ Yes" : "❌ No"}</td>
                    </tr>

                    <tr>
                        <td><strong>Blacklisted</strong></td>
                        <td>
                            {intel.blacklisted ? "🚨 Yes" : "✅ No"}
                        </td>
                    </tr>
                </tbody>
            </table>

            <div
                style={{
                    marginTop: "25px",
                }}
            >
                <strong>Threat Score</strong>

                <div
                    style={{
                        background: "#334155",
                        height: "12px",
                        borderRadius: "15px",
                        marginTop: "10px",
                        overflow: "hidden",
                    }}
                >
                    <div
                        style={{
                            width: `${intel.abuse_score}%`,
                            background: "#ef4444",
                            height: "100%",
                        }}
                    />
                </div>

                <div
                    style={{
                        marginTop: "8px",
                    }}
                >
                    {intel.abuse_score}%
                </div>
            </div>

            <div
                style={{
                    marginTop: "30px",
                }}
            >
                <strong>Open Ports</strong>

                <div
                    style={{
                        display: "flex",
                        gap: "10px",
                        marginTop: "10px",
                        flexWrap: "wrap",
                    }}
                >
                    {intel.open_ports.map((port) => (
                        <span
                            key={port}
                            style={{
                                background: "#0f172a",
                                padding: "8px 15px",
                                borderRadius: "8px",
                                border: "1px solid #475569",
                            }}
                        >
                            {port}
                        </span>
                    ))}
                </div>
            </div>
        </div>
    );
}

export default ThreatIntelCard;