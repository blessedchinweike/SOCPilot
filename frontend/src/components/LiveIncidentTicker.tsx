import { useEffect, useState } from "react";
import socket from "../services/socket";

interface LiveIncident {
    id: number;
    description: string;
    source_ip: string;
    severity: number;
    time: string;
}

function LiveIncidentTicker() {

    const [incidents, setIncidents] =
        useState<LiveIncident[]>([]);

    const [connected, setConnected] =
        useState(false);

    useEffect(() => {

        socket.connect();

        setConnected(true);

        const handler = (event: MessageEvent) => {

            const data = JSON.parse(event.data);

            if (data.type !== "new_alert") return;

            setIncidents(previous => [

                {
                    id: Date.now(),

                    description: data.message,

                    source_ip: data.source_ip,

                    severity: data.severity,

                    time: data.time,
                },

                ...previous,

            ].slice(0, 12));

        };

        socket.onMessage(handler);

        return () => {

            socket.offMessage(handler);

        };

    }, []);

    function severity(level: number) {

        if (level >= 12)
            return {
                text: "Critical",
                color: "#ef4444",
                icon: "🔴",
            };

        if (level >= 8)
            return {
                text: "High",
                color: "#f97316",
                icon: "🟠",
            };

        if (level >= 5)
            return {
                text: "Medium",
                color: "#eab308",
                icon: "🟡",
            };

        return {
            text: "Low",
            color: "#22c55e",
            icon: "🟢",
        };

    }

    return (

        <div
            style={{
                background:
                    "linear-gradient(145deg,#1e293b,#111827)",

                borderRadius: "18px",

                padding: "24px",

                border: "1px solid #334155",

                boxShadow:
                    "0 12px 30px rgba(0,0,0,.35)",

                height: "520px",

                overflowY: "auto",
            }}
        >

            <div
                style={{
                    display: "flex",

                    justifyContent: "space-between",

                    alignItems: "center",

                    marginBottom: "25px",
                }}
            >

                <h2
                    style={{
                        margin: 0,
                        color: "white",
                    }}
                >
                    🚨 Live Incident Feed
                </h2>

                <div
                    style={{
                        display: "flex",

                        alignItems: "center",

                        gap: "8px",

                        color: connected
                            ? "#22c55e"
                            : "#ef4444",

                        fontWeight: 600,

                        fontSize: "14px",
                    }}
                >

                    <span
                        style={{
                            width: "10px",

                            height: "10px",

                            borderRadius: "50%",

                            background: connected
                                ? "#22c55e"
                                : "#ef4444",

                            boxShadow: connected
                                ? "0 0 10px #22c55e"
                                : "0 0 10px #ef4444",
                        }}
                    />

                    {connected
                        ? "LIVE"
                        : "OFFLINE"}

                </div>

            </div>

            {incidents.length === 0 && (

                <div
                    style={{
                        color: "#94a3b8",

                        textAlign: "center",

                        marginTop: "120px",

                        fontSize: "16px",
                    }}
                >
                    Waiting for incoming security events...
                </div>

            )}

            {incidents.map(incident => {

                const sev = severity(
                    incident.severity
                );

                return (

                    <div
                        key={incident.id}

                        style={{
                            background: "#0f172a",

                            borderRadius: "14px",

                            padding: "18px",

                            marginBottom: "16px",

                            borderLeft:
                                `5px solid ${sev.color}`,

                            transition:
                                "all .3s ease",
                        }}
                    >

                        <div
                            style={{
                                display: "flex",

                                justifyContent:
                                    "space-between",

                                alignItems: "center",
                            }}
                        >

                            <div
                                style={{
                                    color: "white",

                                    fontWeight: 700,

                                    fontSize: "16px",
                                }}
                            >
                                {incident.description}
                            </div>

                            <div
                                style={{
                                    color: sev.color,

                                    fontWeight: 700,
                                }}
                            >
                                {sev.icon} {sev.text}
                            </div>

                        </div>

                        <div
                            style={{
                                marginTop: "12px",

                                display: "flex",

                                justifyContent:
                                    "space-between",

                                color: "#94a3b8",

                                fontSize: "14px",
                            }}
                        >

                            <span>
                                🌍 {incident.source_ip}
                            </span>

                            <span>
                                🕒 {incident.time}
                            </span>

                        </div>

                    </div>

                );

            })}

        </div>

    );

}

export default LiveIncidentTicker;