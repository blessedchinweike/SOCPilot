import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";

import api from "../services/api";

import type { Incident } from "../types/incident";
import type { Investigation } from "../types/investigation";
import type { ThreatIntel } from "../types/threatsIntel";
import type { Evidence } from "../types/evidence";


import IncidentCard from "../components/IncidentCard";
import InvestigationCard from "../components/InvestigationCard";
import AIChatCard from "../components/AIChatCard";
import TimelineCard from "../components/TimelineCard";
import AutomationCard from "../components/AutomationCard";
import NotesCard from "../components/NotesCard";
import ThreatIntelCard from "../components/ThreatIntelCard";
import EvidenceCard from "../components/EvidenceCard";
import TimelineFlow from "../components/TimelineFlow";



function riskColor(level:string){

    switch(level.toLowerCase()){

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



function IncidentDetailsPage(){

    const { id } = useParams();


    const [incident,setIncident] =
        useState<Incident | null>(null);


    const [investigation,setInvestigation] =
        useState<Investigation | null>(null);


    const [intel,setIntel] =
        useState<ThreatIntel | null>(null);


    const [evidence,setEvidence] =
        useState<Evidence | null>(null);



    const [loading,setLoading] =
        useState(true);



    useEffect(()=>{


        async function load(){

            try{


                const incidentResponse =
                    await api.get<Incident>(
                        `/incidents/${id}`
                    );


                const selected =
                    incidentResponse.data;


                setIncident(selected);



                const [
                    investigationResponse,
                    intelResponse,
                    evidenceResponse
                ] =
                await Promise.all([


                    api.get<Investigation>(
                        `/investigation/${selected.incident_id}`
                    ),


                    api.get<ThreatIntel>(
                        `/threat-intel/${selected.source_ip}`
                    ),


                    api.get<Evidence>(
                        `/evidence/${selected.incident_id}`
                    )


                ]);



                setInvestigation(
                    investigationResponse.data
                );


                setIntel(
                    intelResponse.data
                );


                setEvidence(
                    evidenceResponse.data
                );



            }
            catch(error){

                console.error(error);

            }
            finally{

                setLoading(false);

            }

        }



        load();


    },[id]);





    if(loading){

        return (

            <h2>
                🤖 SOCPilot analysing incident...
            </h2>

        );

    }



    if(!incident){

        return (

            <h2>
                Incident not found.
            </h2>

        );

    }





    const timeline = [

        {
            title:"Alert Received",
            time:incident.first_seen,
            icon:"🚨",
            color:"#dc2626"
        },


        {
            title:"Incident Created",
            time:incident.first_seen,
            icon:"📁",
            color:"#2563eb"
        },


        {
            title:"AI Investigation",
            time:incident.last_seen,
            icon:"🤖",
            color:"#8b5cf6"
        },


        {
            title:"Threat Intelligence Correlation",
            time:incident.last_seen,
            icon:"🌍",
            color:"#16a34a"
        },


    ];





    return (

    <div>


        {/* INCIDENT HEADER */}


        <div

            style={{

                background:"#0f172a",

                border:
                "1px solid #334155",

                borderRadius:"18px",

                padding:"30px",

                marginBottom:"30px"

            }}

        >


            <h1>

                🚨 Incident #{incident.incident_id}

            </h1>


            <h2
                style={{
                    color:"#38bdf8"
                }}
            >

                {incident.title}

            </h2>



            <div

                style={{

                    display:"flex",

                    gap:"20px",

                    flexWrap:"wrap",

                    marginTop:"20px"

                }}

            >


                <span
                    style={{

                        background:
                        riskColor(
                            incident.severity
                        ),

                        padding:"8px 18px",

                        borderRadius:"20px",

                        fontWeight:"bold"

                    }}
                >

                    {incident.severity}

                </span>



                <span>

                    📌 {incident.status}

                </span>


                <span>

                    🤖 AI Confidence:
                    {" "}
                    {incident.confidence}%

                </span>



                <span>

                    🎯 {incident.mitre_technique}

                </span>



            </div>


        </div>





        <div

            style={{

                display:"grid",

                gridTemplateColumns:
                "2.2fr 1fr",

                gap:"30px"

            }}

        >


        {/* LEFT */}


        <div

            style={{

                display:"flex",

                flexDirection:"column",

                gap:"25px"

            }}

        >



            <IncidentCard
                incident={incident}
            />



            {investigation && (

                <InvestigationCard
                    investigation={
                        investigation
                    }
                />

            )}




            <TimelineFlow
                events={timeline}
            />



            <AIChatCard

                incidentId={
                    incident.incident_id
                }

            />



            <AutomationCard

                incidentId={
                    incident.incident_id
                }

            />



            <TimelineCard

                incidentId={
                    incident.incident_id
                }

            />



            <NotesCard

                incidentId={
                    incident.incident_id
                }

            />


        </div>






        {/* RIGHT */}


        <div

            style={{

                display:"flex",

                flexDirection:"column",

                gap:"25px",

                position:"sticky",

                top:"20px"

            }}

        >



            {intel && (

                <ThreatIntelCard
                    intel={intel}
                />

            )}



            {evidence && (

                <EvidenceCard
                    evidence={evidence}
                />

            )}





            <div

                style={{

                    background:"#1e293b",

                    border:
                    "1px solid #334155",

                    borderRadius:"15px",

                    padding:"25px"

                }}

            >


                <h2>
                    📊 AI Risk Summary
                </h2>



                <p>
                    Alert Count:
                    <strong>
                        {" "}
                        {incident.alerts}
                    </strong>
                </p>


                <p>
                    Confidence:
                    <strong>
                        {" "}
                        {incident.confidence}%
                    </strong>
                </p>


                <p>
                    Source:
                    <strong>
                        {" "}
                        {incident.source_ip}
                    </strong>
                </p>


                <p>
                    Host:
                    <strong>
                        {" "}
                        {incident.hostname}
                    </strong>
                </p>


                <p>
                    User:
                    <strong>
                        {" "}
                        {incident.username}
                    </strong>
                </p>


            </div>



        </div>


        </div>



    </div>

    );

}



export default IncidentDetailsPage;