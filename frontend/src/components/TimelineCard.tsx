import { useEffect, useState } from "react";

import api from "../services/api";

import type { TimelineEvent } from "../types/timeline";
import AIChatCard from "./AIChatCard";

interface Props {
    incidentId: number;
}

function TimelineCard({ incidentId }: Props) {

    const [timeline, setTimeline] =
        useState<TimelineEvent[]>([]);

    const [loading, setLoading] =
        useState(true);

    useEffect(() => {

        const loadTimeline = async () => {

            try {

                const response =
                    await api.get<TimelineEvent[]>(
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

            <h2>
                🕒 Incident Timeline
            </h2>

            {loading ? (

                <p
                    style={{
                        color: "#38bdf8",
                        marginTop: "20px",
                    }}
                >
                    Loading timeline...
                </p>

            ) : timeline.length === 0 ? (

                <p
                    style={{
                        color: "#94a3b8",
                        marginTop: "20px",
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
        alignItems: "flex-start",
        gap: "15px",
        marginBottom: "20px",
    }}
>

    <div
        style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
        }}
    >

        <div
            style={{
                width: "14px",
                height: "14px",
                borderRadius: "50%",
                background: "#38bdf8",
            }}
        />

        {index !== timeline.length - 1 && (
            <div
                style={{
                    width: "2px",
                    height: "55px",
                    background: "#334155",
                }}
            />
        )}

    </div>

    <div>

        <div
            style={{
                color: "#38bdf8",
                fontSize: "13px",
                marginBottom: "5px",
            }}
        >
            {item.time}
        </div>

        <div
            style={{
                fontSize: "15px",
                color: "#e2e8f0",
            }}
        >
            {item.event}
        </div>

    </div>

</div>

                ))

            )}

        </div>

    );

}

export default TimelineCard;