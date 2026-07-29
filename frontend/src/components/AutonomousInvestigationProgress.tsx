import { useEffect, useState } from "react";

const stages = [

    "Loading Incident",

    "Correlating Alerts",

    "Mapping MITRE ATT&CK",

    "Threat Intelligence Lookup",

    "Collecting Evidence",

    "Calculating Risk",

    "Building AI Context",

    "Generating AI Response",

];

function AutonomousInvestigationProgress() {

    const [active, setActive] = useState(0);

    useEffect(() => {

        const timer = setInterval(() => {

            setActive((previous) => {

                if (previous >= stages.length - 1) {

                    clearInterval(timer);

                    return previous;

                }

                return previous + 1;

            });

        }, 800);

        return () => clearInterval(timer);

    }, []);

    return (

        <div
            style={{

                background: "#1e293b",

                borderRadius: 15,

                padding: 25,

                border: "1px solid #334155",

            }}
        >

            <h2
                style={{
                    marginTop: 0,
                }}
            >
                🤖 Autonomous Investigation
            </h2>

            <div
                style={{
                    display: "flex",
                    flexDirection: "column",
                    gap: 14,
                    marginTop: 20,
                }}
            >

                {stages.map((stage, index) => (

                    <div
                        key={stage}

                        style={{

                            color:

                                index < active
                                    ? "#22c55e"

                                    : index === active
                                    ? "#38bdf8"

                                    : "#64748b",

                            fontWeight:
                                index === active
                                    ? 700
                                    : 500,

                            transition: "0.3s",

                        }}
                    >

                        {index < active
                            ? "✓"

                            : index === active
                            ? "⏳"

                            : "○"}

                        {"  "}

                        {stage}

                    </div>

                ))}

            </div>

        </div>

    );

}

export default AutonomousInvestigationProgress;