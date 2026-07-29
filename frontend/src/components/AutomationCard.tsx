import { useEffect, useState } from "react";
import api from "../services/api";

interface Props {
    incidentId: number;
}

interface Playbook {
    name: string;
    priority: string;
    containment: string[];
    eradication: string[];
    recovery: string[];
}

interface Result {
    action: string;
    status: string;
    message: string;
}

function AutomationCard({ incidentId }: Props) {

    const [playbook, setPlaybook] =
        useState<Playbook | null>(null);

    const [results, setResults] =
        useState<Result[]>([]);

    const [loading, setLoading] =
        useState(false);

    useEffect(() => {

        loadPlaybook();

    }, [incidentId]);

    async function loadPlaybook() {

        try {

            const response =
                await api.get(`/playbook/${incidentId}`);

            setPlaybook(response.data);

        } catch (err) {

            console.error(err);

        }

    }

    async function executePlaybook() {

        setLoading(true);

        try {

            const response =
                await api.post(
                    `/playbook/execute/${incidentId}`
                );

            setResults(response.data.results);

        } catch (err) {

            console.error(err);

        } finally {

            setLoading(false);

        }

    }

    if (!playbook) {

        return null;

    }

    return (

        <div
            style={{
                background: "#1e293b",
                borderRadius: "15px",
                padding: "25px",
                border: "1px solid #334155",
                marginTop: "25px",
            }}
        >

            <h2>
                ⚡ Automation Center
            </h2>

            <p
                style={{
                    color: "#94a3b8",
                    marginTop: "8px",
                }}
            >
                {playbook.name}
            </p>

            <div
                style={{
                    marginTop: "15px",
                    marginBottom: "20px",
                }}
            >

                <strong>
                    Priority:
                </strong>

                <span
                    style={{
                        marginLeft: "10px",
                        color: "#f87171",
                    }}
                >
                    {playbook.priority}
                </span>

            </div>

            <hr
                style={{
                    borderColor: "#334155",
                }}
            />

            <h3
                style={{
                    marginTop: "20px",
                }}
            >
                🛡 Containment
            </h3>

            {playbook.containment.map((item) => (

                <div
                    key={item}
                    style={{
                        marginTop: "8px",
                    }}
                >
                    ✅ {item}
                </div>

            ))}

            <h3
                style={{
                    marginTop: "20px",
                }}
            >
                🧹 Eradication
            </h3>

            {playbook.eradication.map((item) => (

                <div
                    key={item}
                    style={{
                        marginTop: "8px",
                    }}
                >
                    🔹 {item}
                </div>

            ))}

            <h3
                style={{
                    marginTop: "20px",
                }}
            >
                🔄 Recovery
            </h3>

            {playbook.recovery.map((item) => (

                <div
                    key={item}
                    style={{
                        marginTop: "8px",
                    }}
                >
                    🔸 {item}
                </div>

            ))}

            <button
                onClick={executePlaybook}
                disabled={loading}
                style={{
                    marginTop: "30px",
                    padding: "12px 20px",
                    background: "#2563eb",
                    color: "white",
                    border: "none",
                    borderRadius: "10px",
                    cursor: "pointer",
                    fontWeight: "bold",
                }}
            >

                {loading
                    ? "Executing..."
                    : "▶ Execute Playbook"}

            </button>

            {results.length > 0 && (

                <>

                    <h3
                        style={{
                            marginTop: "30px",
                        }}
                    >
                        📋 Execution Results
                    </h3>

                    {results.map((r, index) => (

                        <div
                            key={index}
                            style={{
                                background: "#0f172a",
                                marginTop: "12px",
                                padding: "15px",
                                borderRadius: "10px",
                            }}
                        >

                            <strong>
                                {r.action}
                            </strong>

                            <div>
                                Status:
                                {" "}
                                {r.status}
                            </div>

                            <div
                                style={{
                                    color: "#94a3b8",
                                }}
                            >
                                {r.message}
                            </div>

                        </div>

                    ))}

                </>

            )}

        </div>

    );

}

export default AutomationCard;