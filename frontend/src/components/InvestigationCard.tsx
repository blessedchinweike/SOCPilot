import type { Investigation } from "../types/investigation";
import SeverityBadge from "./SeverityBadge";
import ConfidenceBar from "./ConfidenceBar";

interface Props {
    investigation: Investigation;
}

function InvestigationCard({ investigation }: Props) {
    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "15px",
                padding: "30px",
                border: "1px solid #334155",
            }}
        >
            <h2
                style={{
                    marginBottom: "25px",
                }}
            >
                🤖 AI Investigation Report
            </h2>

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns:
                        "repeat(auto-fit,minmax(280px,1fr))",
                    gap: "30px",
                }}
            >
                <div>
                    <h3>AI Assessment</h3>

                    <ConfidenceBar
                        value={investigation.confidence}
                    />

                    <div
                        style={{
                            marginTop: "25px",
                        }}
                    >
                        <strong>Risk Level</strong>

                        <div
                            style={{
                                marginTop: "10px",
                            }}
                        >
                            <SeverityBadge
                                severity={investigation.risk}
                            />
                        </div>
                    </div>
                </div>
            </div>

            <hr
                style={{
                    margin: "30px 0",
                    borderColor: "#334155",
                }}
            />

            <h3>🧠 AI Summary</h3>

            <p
                style={{
                    lineHeight: 1.8,
                    color: "#cbd5e1",
                }}
            >
                {investigation.summary}
            </p>

            <h3
                style={{
                    marginTop: "30px",
                }}
            >
                💥 Potential Impact
            </h3>

            <p
                style={{
                    lineHeight: 1.8,
                    color: "#cbd5e1",
                }}
            >
                {investigation.impact}
            </p>

            <h3
                style={{
                    marginTop: "30px",
                    marginBottom: "20px",
                }}
            >
                ✅ Recommended Actions
            </h3>

            <div
                style={{
                    display: "grid",
                    gap: "15px",
                }}
            >
                {investigation.recommendations.map(
                    (item, index) => (
                        <div
                            key={index}
                            style={{
                                background: "#0f172a",
                                padding: "16px",
                                borderRadius: "10px",
                                borderLeft:
                                    "4px solid #22c55e",
                            }}
                        >
                            ✅ {item}
                        </div>
                    )
                )}
            </div>
        </div>
    );
}

export default InvestigationCard;