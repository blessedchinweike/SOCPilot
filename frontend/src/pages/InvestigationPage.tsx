import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";

import api from "../services/api";

export default function InvestigationPage() {

    const { id } = useParams();

    const navigate = useNavigate();

    const [incident, setIncident] = useState<any>(null);

    const [analysis, setAnalysis] = useState<any>(null);

    const [related, setRelated] = useState<any[]>([]);

    const [loading, setLoading] = useState(true);

    const [error, setError] = useState<string | null>(null);

    useEffect(() => {

        load();

    }, [id]);

    async function load() {

        setLoading(true);
        setError(null);

        if (!id) {

            setIncident(null);
            setAnalysis(null);
            setRelated([]);
            setLoading(false);
            return;

        }

        try {

            const incidentResponse =
                await api.get(`/incidents/${id}`);

            setIncident(
                incidentResponse.data ?? null
            );

            try {

                const analysisResponse =
                    await api.get(`/analysis/${id}`);

                setAnalysis(
                    analysisResponse.data ?? null
                );

            }

            catch {

                setAnalysis(null);

            }

            try {

                const relatedResponse =
                    await api.get(
                        `/memory/${id}/similar`
                    );

                const payload = relatedResponse.data;

                setRelated(
                    Array.isArray(payload)
                        ? payload
                        : payload
                            ? [payload]
                            : []
                );

            }

            catch {

                setRelated([]);

            }

        }

        catch (err) {

            console.error(err);
            setIncident(null);
            setError("Unable to load investigation details.");

        }

        finally {

            setLoading(false);

        }

    }

    if (loading) {

        return (

            <div
                style={{
                    padding:40,
                    color:"#38bdf8",
                    fontSize:22,
                }}
            >

                Loading Investigation...

            </div>

        );

    }

    if (!incident) {

        return (

            <div
                style={{
                    padding:40,
                }}
            >

                {error ?? "Incident not found."}

            </div>

        );

    }

    const confidenceValue = normalizeConfidence(
        analysis?.confidence ?? incident?.confidence ?? 0
    );

    const timelineItems = Array.isArray(analysis?.attack_chain)
        ? analysis.attack_chain
        : typeof analysis?.attack_chain === "string" && analysis.attack_chain.trim()
            ? [analysis.attack_chain]
            : [];

    const executiveSummary = formatText(
        analysis?.executive_summary ?? analysis?.summary
    );

    const technicalSummary = formatText(analysis?.technical_summary);

    const businessImpact = formatText(analysis?.business_impact);

    const rootCause = formatText(analysis?.root_cause);

    const attackStory = formatText(analysis?.attack_story ?? analysis?.attack_chain);

    const recommendationsText = Array.isArray(analysis?.recommendations)
        ? analysis.recommendations.filter(Boolean).join("\n• ")
        : formatText(analysis?.recommendations);

    return (

        <div
            style={{
                display:"grid",
                gap:"25px",
                padding:"30px",
            }}
        >

            <div
                style={{
                    background:"#111827",
                    border:"1px solid #1f2937",
                    borderRadius:"18px",
                    padding:"25px",
                }}
            >

                <div
                    style={{
                        display:"flex",
                        justifyContent:"space-between",
                        alignItems:"center",
                    }}
                >

                    <div>

                        <h1
                            style={{
                                margin:0,
                            }}
                        >

                            Incident #{incident.id}

                        </h1>

                        <p
                            style={{
                                color:"#94a3b8",
                                marginTop:8,
                            }}
                        >

                            {incident.title}

                        </p>

                    </div>

                    <button

                        onClick={()=>

                            navigate(
                                `/copilot?incident=${incident.id}`
                            )

                        }

                        style={{

                            background:"#2563eb",

                            color:"white",

                            border:"none",

                            padding:"12px 20px",

                            borderRadius:"10px",

                            cursor:"pointer",

                            fontWeight:"bold",

                        }}

                    >

                        🤖 Ask SOCPilot

                    </button>

                </div>

                <div
                    style={{
                        display:"grid",
                        gridTemplateColumns:"repeat(4,1fr)",
                        gap:"18px",
                        marginTop:"30px",
                    }}
                >

                    <Info
                        title="Severity"
                        value={incident.severity}
                    />

                    <Info
                        title="Status"
                        value={incident.status}
                    />

                    <Info
                        title="Confidence"
                        value={`${confidenceValue}%`}
                    />

                    <Info
                        title="MITRE"
                        value={incident.mitre_technique}
                    />

                    <Info
                        title="Source IP"
                        value={incident.source_ip}
                    />

                    <Info
                        title="Destination IP"
                        value={incident.destination_ip ?? "-"}
                    />

                    <Info
                        title="MITRE Name"
                        value={incident.mitre_name}
                    />

                    <Info
                        title="Hostname"
                        value={incident.hostname ?? "-"}
                    />

                </div>

            </div>

            <div
                style={{
                    background:"#111827",
                    border:"1px solid #1f2937",
                    borderRadius:"18px",
                    padding:"25px",
                }}
            >

                <h2>

                    🧠 AI Investigation Workspace

                </h2>

                <ConfidenceBar

                    confidence={confidenceValue}

                />

                <Section

                    title="Executive Summary"

                    text={executiveSummary}

                />

                <Section

                    title="Technical Summary"

                    text={technicalSummary}

                />

                <Section

                    title="Business Impact"

                    text={businessImpact}

                />
                                <Section

                    title="Root Cause"

                    text={rootCause}

                />

                <Section

                    title="Attack Story"

                    text={attackStory}

                />

                <Section

                    title="Recommendations"

                    text={recommendationsText}

                />

            </div>

            <div

                style={{

                    display:"grid",

                    gridTemplateColumns:"1fr 1fr",

                    gap:"25px",

                }}

            >

                <div

                    style={{

                        background:"#111827",

                        border:"1px solid #1f2937",

                        borderRadius:"18px",

                        padding:"25px",

                    }}

                >

                    <h2>

                        Attack Timeline

                    </h2>

                    {

                        timelineItems.length

                        ?

                        timelineItems.map(

                            (item:any,index:number)=>(

                                <Timeline

                                    key={index}

                                    text={

                                        typeof item==="string"

                                        ? item

                                        : item.description ??

                                          JSON.stringify(item)

                                    }

                                />

                            )

                        )

                        :

                        <>

                            <Timeline text="🚨 Alert Received"/>

                            <Timeline text="🔗 Incident Correlated"/>

                            <Timeline text="🧠 AI Investigation Started"/>

                            <Timeline text="⚡ Response Ready"/>

                        </>

                    }

                </div>

                <div

                    style={{

                        background:"#111827",

                        border:"1px solid #1f2937",

                        borderRadius:"18px",

                        padding:"25px",

                    }}

                >

                    <h2>

                        Evidence

                    </h2>

                    <Evidence

                        title="Source IP"

                        value={incident.source_ip}

                    />

                    <Evidence

                        title="Destination IP"

                        value={incident.destination_ip ?? "-"}

                    />

                    <Evidence

                        title="MITRE Technique"

                        value={incident.mitre_technique}

                    />

                    <Evidence

                        title="MITRE Name"

                        value={incident.mitre_name}

                    />

                    <Evidence

                        title="Severity"

                        value={incident.severity}

                    />

                    <Evidence

                        title="Status"

                        value={incident.status}

                    />

                </div>

            </div>

            <div

                style={{

                    background:"#111827",

                    border:"1px solid #1f2937",

                    borderRadius:"18px",

                    padding:"25px",

                }}

            >

                <h2>

                    Similar Incidents

                </h2>

                {

                    related.length===0

                    ?

                    <p

                        style={{

                            color:"#94a3b8",

                        }}

                    >

                        No similar incidents found.

                    </p>

                    :

                    related.map(

                        (item:any,index:number)=>(

                            <div

                                key={index}

                                style={{

                                    padding:"15px",

                                    marginTop:"15px",

                                    background:"#0f172a",

                                    borderRadius:"12px",

                                    border:"1px solid #334155",

                                }}

                            >

                                <strong>

                                    Incident #

                                    {item.incident_id}

                                </strong>

                                <div

                                    style={{

                                        color:"#94a3b8",

                                        marginTop:"6px",

                                    }}

                                >

                                    {item.summary}

                                </div>

                            </div>

                        )

                    )

                }

            </div>

        </div>

    );

}

function normalizeConfidence(value: any) {

    const parsed = Number(value);

    if (!Number.isFinite(parsed)) {

        return 0;

    }

    return Math.min(100, Math.max(0, parsed));

}

function formatText(value: any) {

    if (value === null || value === undefined || value === "") {

        return "-";

    }

    if (Array.isArray(value)) {

        return value.filter(Boolean).join("\n• ");

    }

    return String(value);

}

function Info({

    title,

    value,

}: any) {

    return (

        <div

            style={{

                background:"#0f172a",

                padding:"18px",

                borderRadius:"12px",

                border:"1px solid #1e293b",

            }}

        >

            <div

                style={{

                    color:"#94a3b8",

                    fontSize:"13px",

                }}

            >

                {title}

            </div>

            <div

                style={{

                    marginTop:"8px",

                    fontSize:"16px",

                    fontWeight:700,

                    color:"white",

                    wordBreak:"break-word",

                }}

            >

                {value}

            </div>

        </div>

    );

}

function Section({

    title,

    text,

}: any) {

    return (

        <div

            style={{

                marginTop:"30px",

            }}

        >

            <h3

                style={{

                    marginBottom:"10px",

                }}

            >

                {title}

            </h3>

            <div

                style={{

                    background:"#0f172a",

                    border:"1px solid #1e293b",

                    borderRadius:"12px",

                    padding:"18px",

                    color:"#d1d5db",

                    lineHeight:1.8,

                    whiteSpace:"pre-wrap",

                }}

            >

                {text || "-"}

            </div>

        </div>

    );

}

function Timeline({

    text,

}: any) {

    return (

        <div

            style={{

                display:"flex",

                alignItems:"center",

                gap:"12px",

                marginTop:"16px",

                padding:"16px",

                background:"#0f172a",

                borderLeft:"4px solid #38bdf8",

                borderRadius:"10px",

                border:"1px solid #1e293b",

            }}

        >

            <div

                style={{

                    width:10,

                    height:10,

                    borderRadius:"50%",

                    background:"#38bdf8",

                }}

            />

            <div>

                {text}

            </div>

        </div>

    );

}

function Evidence({

    title,

    value,

}: any) {

    return (

        <div

            style={{

                marginTop:"16px",

                padding:"16px",

                background:"#0f172a",

                borderRadius:"12px",

                border:"1px solid #1e293b",

            }}

        >

            <div

                style={{

                    color:"#94a3b8",

                    fontSize:"13px",

                }}

            >

                {title}

            </div>

            <div

                style={{

                    marginTop:"8px",

                    fontWeight:700,

                    color:"white",

                    wordBreak:"break-word",

                }}

            >

                {value}

            </div>

        </div>

    );

}

function ConfidenceBar({

    confidence,

}: any) {

    return (

        <div

            style={{

                marginTop:"25px",

                marginBottom:"35px",

            }}

        >

            <div

                style={{

                    display:"flex",

                    justifyContent:"space-between",

                    marginBottom:"8px",

                }}

            >

                <span>

                    AI Confidence

                </span>

                <span

                    style={{

                        color:"#22c55e",

                        fontWeight:"bold",

                    }}

                >

                    {confidence}%

                </span>

            </div>

            <div

                style={{

                    height:"12px",

                    background:"#1e293b",

                    borderRadius:"20px",

                    overflow:"hidden",

                }}

            >

                <div

                    style={{

                        width:`${confidence}%`,

                        height:"100%",

                        background:
                            "linear-gradient(90deg,#22c55e,#38bdf8)",

                        transition:"width .5s ease",

                    }}

                />

            </div>

        </div>

    );

}