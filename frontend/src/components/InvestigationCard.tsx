import type { Investigation } from "../types/investigation";


interface Props {
    investigation: Investigation;
}



function riskColor(risk:string){

    switch(risk.toLowerCase()){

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




function InvestigationCard({
    investigation
}: Props){


    return (

        <div

            style={{

                background:"#1e293b",

                border:
                "1px solid #334155",

                borderRadius:"18px",

                padding:"25px"

            }}

        >



            <h2
                style={{
                    marginTop:0,
                    marginBottom:"25px"
                }}
            >

                🤖 SOCPilot AI Investigation

            </h2>





            {/* AI DECISION */}

            <div

                style={{

                    background:"#0f172a",

                    padding:"20px",

                    borderRadius:"14px",

                    marginBottom:"25px"

                }}

            >

                <h3
                    style={{
                        color:"#38bdf8"
                    }}
                >

                    🧠 AI Decision

                </h3>



                <div
                    style={{
                        display:"flex",
                        gap:"15px",
                        flexWrap:"wrap"
                    }}
                >


                    <span

                        style={{

                            background:
                            riskColor(
                                investigation.risk
                            ),

                            padding:
                            "8px 18px",

                            borderRadius:
                            "20px",

                            fontWeight:"bold"

                        }}

                    >

                        {investigation.risk}

                    </span>



                    <span
                        style={{
                            color:"#22c55e",
                            fontWeight:"bold"
                        }}
                    >

                        Confidence:
                        {" "}
                        {investigation.confidence}%

                    </span>


                </div>


            </div>





            {/* MITRE */}

            <div
                style={{
                    marginBottom:"25px"
                }}
            >

                <h3
                    style={{
                        color:"#38bdf8"
                    }}
                >

                    🎯 MITRE ATT&CK Mapping

                </h3>



                <div
                    style={{
                        background:"#0f172a",
                        padding:"18px",
                        borderRadius:"12px"
                    }}
                >

                    <p>

                        Technique:
                        <strong>
                            {" "}
                            {
                            investigation.incident
                            .mitre_technique
                            }
                        </strong>

                    </p>


                    <p>

                        Name:
                        <strong>
                            {" "}
                            {
                            investigation.incident
                            .mitre_name
                            }
                        </strong>

                    </p>


                    <p>

                        Tactic:
                        <strong>
                            {" "}
                            {
                            investigation.incident
                            .mitre_tactic
                            }
                        </strong>

                    </p>


                </div>


            </div>







            {/* SUMMARY */}

            <div
                style={{
                    marginBottom:"25px"
                }}
            >

                <h3
                    style={{
                        color:"#38bdf8"
                    }}
                >

                    🔍 AI Analysis Summary

                </h3>


                <p
                    style={{

                        color:"#cbd5e1",

                        lineHeight:1.8

                    }}
                >

                    {investigation.summary}

                </p>


            </div>







            {/* IMPACT */}

            <div
                style={{
                    marginBottom:"25px"
                }}
            >

                <h3
                    style={{
                        color:"#38bdf8"
                    }}
                >

                    ⚠️ Business Impact

                </h3>



                <div
                    style={{
                        background:"#111827",
                        padding:"18px",
                        borderRadius:"12px",
                        color:"#cbd5e1"
                    }}
                >

                    {investigation.impact}


                </div>


            </div>







            {/* RECOMMENDATIONS */}

            <div>

                <h3
                    style={{
                        color:"#38bdf8"
                    }}
                >

                    🛡 Recommended Actions

                </h3>



                <ul
                    style={{

                        color:"#cbd5e1",

                        lineHeight:1.8

                    }}
                >

                {
                    investigation.recommendations.map(
                        (item,index)=>(

                            <li
                                key={index}
                            >
                                {item}
                            </li>

                        )
                    )
                }


                </ul>


            </div>




        </div>


    );


}



export default InvestigationCard;