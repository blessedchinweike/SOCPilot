import { useEffect, useState } from "react";

import api from "../services/api";

import type { TimelineEvent } from "../types/timeline";

interface Props {
    incidentId: number;
}

function TimelineCard({ incidentId }: Props) {
    const [timeline, setTimeline] = useState<TimelineEvent[]>([]);

    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const loadTimeline = async () => {
            setLoading(true);

            try {
                const response = await api.get<TimelineEvent[]>(
                    `/timeline/${incidentId}`
                );

                setTimeline(response.data);
            } catch (error) {
                console.error(error);
                setTimeline([]);
            } finally {
                setLoading(false);
            }
        };

        loadTimeline();
    }, [incidentId]);

    return (
        <div
            style={{
                background: "#1e293b",
                padding: "25px",
                borderRadius: "15px",
                border: "1px solid #334155",
                marginTop: "25px",
            }}
        >
            <h2
                style={{
                    marginBottom: "20px",
                }}
            >
                🕒 Incident Timeline
            </h2>

            {loading ? (
                <p
                    style={{
                        color: "#38bdf8",
                    }}
                >
                    Loading timeline...
                </p>
            ) : timeline.length === 0 ? (
                <p
                    style={{
                        color: "#94a3b8",
                    }}
                >
                    No timeline available.
                </p>
            ) : (
                timeline.map((item, index) => (
                    <div
                        key={index}
                        style={{
                            display: "flex",
                            gap: "20px",
                            padding: "15px 0",
                            borderBottom:
                                index === timeline.length - 1
                                    ? "none"
                                    : "1px solid #334155",
                        }}
                    >
                        <strong
                            style={{
                                color: "#38bdf8",
                                minWidth: "120px",
                            }}
                        >
                            {item.time}
                        </strong>

                        <span>{item.event}</span>
                    </div>
                ))
            )}
        </div>
    );
}

export default TimelineCard;