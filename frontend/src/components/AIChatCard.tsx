import { useState } from "react";


import AutonomousInvestigationProgress from "./AutonomousInvestigationProgress";

interface Props {
    incidentId: number;
}

function AIChatCard({ incidentId }: Props) {

    const [question, setQuestion] = useState("");

    const [response, setResponse] = useState("");

    const [loading, setLoading] = useState(false);

    const askAI = async () => {

        if (!question.trim()) return;

        setLoading(true);

        setResponse("");

        try {

            const res = await fetch(
                "http://localhost:8000/copilot/chat/stream",
                {

                    method: "POST",

                    headers: {
                        "Content-Type": "application/json",
                    },

                    body: JSON.stringify({

                        incident_id: incidentId,

                        question,

                    }),

                }
            );

            const reader = res.body?.getReader();

            if (!reader) {

                setLoading(false);

                return;

            }

            const decoder = new TextDecoder();

            while (true) {

                const { done, value } =
                    await reader.read();

                if (done) break;

                const chunk =
                    decoder.decode(value);

                setResponse(previous => previous + chunk);

            }

        } catch (err) {

            console.error(err);

            setResponse(
                "Unable to contact SOCPilot AI."
            );

        } finally {

            setLoading(false);

        }

    };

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
                🤖 SOCPilot Copilot
            </h2>

            <textarea

                rows={4}

                value={question}

                onChange={(e) =>
                    setQuestion(e.target.value)
                }

                placeholder="Ask SOCPilot about this incident..."

                style={{
                    width: "100%",
                    marginTop: 20,
                    padding: 12,
                    borderRadius: 10,
                    background: "#0f172a",
                    color: "white",
                    border: "1px solid #334155",
                    resize: "vertical",
                }}

            />

            <button

                onClick={askAI}

                disabled={loading}

                style={{

                    marginTop: 15,

                    padding: "10px 18px",

                    borderRadius: 10,

                    background: "#2563eb",

                    color: "white",

                    border: "none",

                    cursor: "pointer",

                    fontWeight: 600,

                }}

            >

                {loading
                    ? "Investigating..."
                    : "Ask SOCPilot"}

            </button>

            {loading && (

                <div
                    style={{
                        marginTop: 25,
                    }}
                >

                    <AutonomousInvestigationProgress />

                </div>

            )}

            <div

                style={{

                    marginTop: 25,

                    background: "#0f172a",

                    borderRadius: 10,

                    padding: 20,

                    minHeight: 200,

                    whiteSpace: "pre-wrap",

                    color: "#e2e8f0",

                    lineHeight: 1.7,

                    fontFamily: "monospace",

                }}

            >

                {response}

                {loading && (

                    <span
                        style={{
                            color: "#38bdf8",
                        }}
                    >
                        █
                    </span>

                )}

            </div>

        </div>

    );

}

export default AIChatCard;