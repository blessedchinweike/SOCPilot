import { useEffect, useState } from "react";
import api from "../services/api";

export default function ThreatIntelPage() {

    const [data, setData] = useState<any[]>([]);

    useEffect(() => {

        load();

    }, []);

    async function load() {

        try {

            const response =
                await api.get("/threat-intel/");

            setData(response.data);

        }

        catch (error) {

            console.error(error);

        }

    }

    return (

        <div>

            <div
                style={{
                    background: "#0f172a",
                    border: "1px solid #1e293b",
                    borderRadius: "18px",
                    padding: "25px",
                    marginBottom: "25px",
                }}
            >

                <h1
                    style={{
                        margin: 0,
                    }}
                >
                    🌍 Threat Intelligence
                </h1>

                <p
                    style={{
                        color: "#94a3b8",
                        marginTop: "10px",
                    }}
                >
                    External enrichment of malicious IP addresses and indicators.
                </p>

            </div>

            <table
                style={{
                    width: "100%",
                    borderCollapse: "collapse",
                    background: "#0f172a",
                    borderRadius: "16px",
                    overflow: "hidden",
                }}
            >

                <thead>

                    <tr
                        style={{
                            background: "#1e293b",
                        }}
                    >

                        <th style={cell}>IP Address</th>

                        <th style={cell}>Provider</th>

                        <th style={cell}>Country</th>

                        <th style={cell}>Reputation</th>

                    </tr>

                </thead>

                <tbody>

                    {data.map((item: any) => (

                        <tr
                            key={item.ip}
                            style={{
                                borderBottom: "1px solid #1e293b",
                            }}
                        >

                            <td style={cell}>{item.ip}</td>

                            <td style={cell}>{item.provider}</td>

                            <td style={cell}>{item.country}</td>

                            <td
                                style={{
                                    ...cell,
                                    color:
                                        item.reputation === "Malicious"
                                            ? "#ef4444"
                                            : item.reputation === "Suspicious"
                                            ? "#f59e0b"
                                            : "#22c55e",
                                    fontWeight: "bold",
                                }}
                            >
                                {item.reputation}
                            </td>

                        </tr>

                    ))}

                </tbody>

            </table>

        </div>

    );

}

const cell = {

    padding: "18px",

    textAlign: "left" as const,

};