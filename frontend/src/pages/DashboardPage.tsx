import { useEffect, useState } from "react";

import api from "../services/api";

import StatCard from "../components/StatCard";
import SeverityChart from "../components/SeverityChart";
import MitreChart from "../components/MitreChart";
import TopIPChart from "../components/charts/TopIPChart";
import LiveIncidentTicker from "../components/LiveIncidentTicker";


interface DashboardData {

    total_alerts:number;

    critical_alerts:number;

    high_alerts:number;

    total_incidents:number;

    severity:{
        critical:number;
        high:number;
        medium:number;
        low:number;
    };

    mitre:{
        technique:string;
        count:number;
    }[];

    top_source_ips:{
        ip:string;
        alerts:number;
    }[];

}



function DashboardPage(){

    const [data,setData] =
        useState<DashboardData | null>(null);


    const [loading,setLoading] =
        useState(true);



    useEffect(()=>{

        async function load(){

            try{

                const response =
                    await api.get(
                        "/dashboard/"
                    );


                setData(
                    response.data
                );


            }catch(error){

                console.error(
                    error
                );

            }
            finally{

                setLoading(false);

            }

        }


        load();


    },[]);



    if(loading){

        return (

            <div
                style={{
                    color:"#38bdf8",
                    fontSize:"22px"
                }}
            >
                🤖 Loading SOCPilot SOC...
            </div>

        );

    }



    if(!data){

        return (

            <h2>
                Unable to load dashboard
            </h2>

        );

    }



    return (

        <div>


            {/* HEADER */}

            <div
                style={{
                    background:"#0f172a",
                    border:"1px solid #1e293b",
                    borderRadius:"18px",
                    padding:"30px",
                    marginBottom:"30px",
                    display:"flex",
                    justifyContent:"space-between",
                    alignItems:"center"
                }}
            >

                <div>

                    <h1
                        style={{
                            margin:0,
                            fontSize:"32px"
                        }}
                    >
                        🛡 SOCPilot SOC Dashboard
                    </h1>


                    <p
                        style={{
                            color:"#94a3b8",
                            marginTop:"10px"
                        }}
                    >
                        AI-powered Security Operations Center
                        for automated detection,
                        correlation and response
                    </p>

                </div>



                <div
                    style={{
                        textAlign:"right"
                    }}
                >

                    <div
                        style={{
                            color:"#22c55e",
                            fontWeight:"bold",
                            fontSize:"18px"
                        }}
                    >
                        🟢 AI ONLINE
                    </div>


                    <small
                        style={{
                            color:"#94a3b8"
                        }}
                    >
                        Ollama • llama3.2:3b
                    </small>

                </div>


            </div>




            {/* STAT CARDS */}


            <div
                style={{
                    display:"grid",
                    gridTemplateColumns:
                    "repeat(4,1fr)",
                    gap:"20px",
                    marginBottom:"30px"
                }}
            >

                <StatCard
                    title="Total Alerts"
                    value={
                        data.total_alerts
                    }
                />


                <StatCard
                    title="Critical Alerts"
                    value={
                        data.critical_alerts
                    }
                />


                <StatCard
                    title="High Alerts"
                    value={
                        data.high_alerts
                    }
                />


                <StatCard
                    title="Active Incidents"
                    value={
                        data.total_incidents
                    }
                />

            </div>





            {/* CHARTS */}


            <div
                style={{
                    display:"grid",
                    gridTemplateColumns:
                    "1fr 1fr",
                    gap:"25px",
                    marginBottom:"30px"
                }}
            >

                <div className="panel">

                    <h2>
                        🚨 Severity Distribution
                    </h2>

                    <SeverityChart
                        severity={
                            data.severity
                        }
                    />

                </div>



                <div className="panel">

                    <h2>
                        🎯 MITRE ATT&CK Activity
                    </h2>


                    <MitreChart
                        mitre={
                            data.mitre
                        }
                    />


                </div>


            </div>





            <div
                style={{
                    display:"grid",
                    gridTemplateColumns:
                    "1fr 1fr",
                    gap:"25px"
                }}
            >


                <div className="panel">

                    <h2>
                        🌍 Top Source IPs
                    </h2>


                    <TopIPChart
                        ips={
                            data.top_source_ips
                        }
                    />

                </div>




                <LiveIncidentTicker />


            </div>



        </div>

    );

}


export default DashboardPage;