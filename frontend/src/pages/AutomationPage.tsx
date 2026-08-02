import { useEffect, useState } from "react";

import api from "../services/api";

export default function AutomationPage() {

    const [jobs, setJobs] = useState<any[]>([]);

    useEffect(() => {

        load();

    }, []);

    async function load() {

        try {

            const response =
                await api.get("/autonomous/");

            setJobs(response.data);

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

                <h1>
                    ⚡ Autonomous Response Engine
                </h1>

                <p
                    style={{
                        color:"#94a3b8",
                    }}
                >
                    AI-driven automated response actions executed by SOCPilot.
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

                        <th style={cell}>Action</th>

                        <th style={cell}>Status</th>

                        <th style={cell}>Time</th>

                    </tr>

                </thead>

                <tbody>

                    {jobs.map((job:any)=>(

                        <tr
                            key={job.id}
                            style={{
                                borderBottom:"1px solid #1e293b",
                            }}
                        >

                            <td style={cell}>
                                {job.incident}
                            </td>

                            <td style={cell}>
                                {job.action}
                            </td>

                            <td
                                style={{
                                    ...cell,
                                    color:
                                        job.status==="Completed"
                                        ? "#22c55e"
                                        : "#f59e0b",
                                    fontWeight:"bold",
                                }}
                            >
                                {job.status}
                            </td>

                            <td style={cell}>
                                {job.created_at}
                            </td>

                        </tr>

                    ))}

                </tbody>

            </table>

        </div>

    );

}

const cell={

    padding:"18px",

    textAlign:"left" as const,

};