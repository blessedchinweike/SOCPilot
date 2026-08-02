import { useEffect, useState } from "react";

import api from "../services/api";

export default function ReportsPage() {

    const [reports, setReports] = useState<any[]>([]);

    useEffect(() => {

        loadReports();

    }, []);

    async function loadReports() {

        try {

            const response =
                await api.get("/report/");

            setReports(response.data);

        }

        catch (err) {

            console.error(err);

        }

    }

    return (

        <div>

            <div
                style={{
                    background:"#0f172a",
                    border:"1px solid #1e293b",
                    borderRadius:"18px",
                    padding:"25px",
                    marginBottom:"25px",
                }}
            >

                <h1
                    style={{
                        margin:0,
                    }}
                >
                    📄 Investigation Reports
                </h1>

                <p
                    style={{
                        color:"#94a3b8",
                        marginTop:"10px",
                    }}
                >
                    AI-generated investigation summaries ready for SOC analysts.
                </p>

            </div>

            <table
                style={{
                    width:"100%",
                    borderCollapse:"collapse",
                    background:"#0f172a",
                    borderRadius:"16px",
                    overflow:"hidden",
                }}
            >

                <thead>

                    <tr
                        style={{
                            background:"#1e293b",
                        }}
                    >

                        <th style={cell}>Incident</th>

                        <th style={cell}>Severity</th>

                        <th style={cell}>Status</th>

                        <th style={cell}>Created</th>

                        <th style={cell}>Report</th>

                    </tr>

                </thead>

                <tbody>

                    {reports.map((report:any)=>(

                        <tr
                            key={report.id}
                            style={{
                                borderBottom:"1px solid #1e293b",
                            }}
                        >

                            <td style={cell}>
                                {report.title}
                            </td>

                            <td style={cell}>
                                {report.severity}
                            </td>

                            <td style={cell}>
                                {report.status}
                            </td>

                            <td style={cell}>
                                {new Date(
                                    report.created_at
                                ).toLocaleString()}
                            </td>

                            <td style={cell}>

                                <button
                                    style={{
                                        background:"#2563eb",
                                        color:"white",
                                        border:"none",
                                        padding:"8px 16px",
                                        borderRadius:"8px",
                                        cursor:"pointer",
                                    }}
                                >
                                    View
                                </button>

                            </td>

                        </tr>

                    ))}

                </tbody>

            </table>

        </div>

    );

}

const cell = {

    padding:"18px",

    textAlign:"left" as const,

};