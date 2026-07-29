import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import api from "../services/api";

import type { Incident } from "../types/incident";


function severityColor(severity:string){

    switch(severity.toLowerCase()){

        case "critical":
            return "#dc2626";

        case "high":
            return "#ea580c";

        case "medium":
            return "#d97706";

        default:
            return "#22c55e";
    }

}



function IncidentsPage(){

    const navigate = useNavigate();


    const [incidents,setIncidents] =
        useState<Incident[]>([]);


    const [search,setSearch] =
        useState("");



    useEffect(()=>{


        async function loadIncidents(){

            try{

                const response =
                    await api.get(
                        "/incidents/"
                    );


                setIncidents(
                    response.data
                );


            }catch(error){

                console.error(
                    error
                );

            }

        }


        loadIncidents();


    },[]);




    const filtered =
        incidents.filter((incident)=>{

            const value =
                search.toLowerCase();


            return (

                incident.source_ip
                ?.toLowerCase()
                .includes(value)

                ||

                incident.mitre_technique
                ?.toLowerCase()
                .includes(value)

                ||

                incident.status
                ?.toLowerCase()
                .includes(value)

            );

        });



    return (

        <div>


            {/* HEADER */}

            <div
                style={{
                    background:"#0f172a",
                    border:"1px solid #1e293b",
                    borderRadius:"18px",
                    padding:"30px",
                    marginBottom:"25px",
                }}
            >

                <h1
                    style={{
                        margin:0,
                    }}
                >
                    🚨 Incident Queue
                </h1>


                <p
                    style={{
                        color:"#94a3b8",
                    }}
                >
                    Security incidents requiring SOC investigation
                </p>


            </div>





            {/* SEARCH */}

            <input

                placeholder="Search IP, MITRE technique, status..."

                value={search}

                onChange={(e)=>
                    setSearch(e.target.value)
                }


                style={{

                    width:"100%",

                    padding:"15px",

                    borderRadius:"12px",

                    border:
                    "1px solid #334155",

                    background:"#0f172a",

                    color:"white",

                    marginBottom:"25px",

                    outline:"none",

                }}

            />






            {/* TABLE */}

            <div

                style={{

                    background:"#1e293b",

                    border:
                    "1px solid #334155",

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


                    <thead>

                        <tr
                            style={{
                                background:"#0f172a",
                            }}
                        >

                            <th>ID</th>

                            <th>Severity</th>

                            <th>Source IP</th>

                            <th>MITRE</th>

                            <th>Status</th>

                            <th>Action</th>


                        </tr>


                    </thead>



                    <tbody>


                    {
                        filtered.map((incident)=>(


                            <tr

                                key={
                                    incident.incident_id
                                }

                                style={{
                                    borderTop:
                                    "1px solid #334155"
                                }}

                            >

                                <td>
                                    #
                                    {
                                      incident.incident_id
                                    }
                                </td>


                                <td>

                                    <span

                                        style={{

                                            background:
                                            severityColor(
                                                incident.severity
                                            ),

                                            padding:
                                            "6px 12px",

                                            borderRadius:
                                            "20px",

                                            fontWeight:
                                            "bold",

                                        }}

                                    >

                                        {
                                            incident.severity
                                        }


                                    </span>

                                </td>



                                <td>
                                    {
                                      incident.source_ip
                                    }
                                </td>


                                <td>
                                    {
                                      incident.mitre_technique
                                    }
                                </td>



                                <td>
                                    {
                                      incident.status
                                    }
                                </td>



                                <td>

                                    <button

                                        onClick={()=>{

                                            navigate(
                                              `/incident/${incident.incident_id}`
                                            );

                                        }}

                                        style={{

                                            background:"#2563eb",

                                            color:"white",

                                            border:"none",

                                            padding:
                                            "10px 18px",

                                            borderRadius:
                                            "10px",

                                            cursor:"pointer",

                                            fontWeight:"bold",

                                        }}

                                    >

                                        🔍 Investigate

                                    </button>


                                </td>


                            </tr>


                        ))
                    }


                    </tbody>


                </table>


            </div>



        </div>

    );

}


export default IncidentsPage;