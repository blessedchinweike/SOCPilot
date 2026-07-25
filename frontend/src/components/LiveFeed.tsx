import type { LiveEvent } from "../types/liveEvent";

interface Props {
    events: LiveEvent[];
}

function LiveFeed({ events }: Props) {
    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "15px",
                padding: "25px",
                border: "1px solid #334155",
                marginTop: "30px",
            }}
        >
            <h2
                style={{
                    marginBottom: "20px",
                }}
            >
                🔴 Live Activity
            </h2>

            {events.length === 0 ? (
                <p
                    style={{
                        color: "#94a3b8",
                    }}
                >
                    Waiting for live events...
                </p>
            ) : (
                <div
                    style={{
                        display: "flex",
                        flexDirection: "column",
                        gap: "15px",
                    }}
                >
                    {events.map((event) => (
                        <div
                            key={event.id}
                            style={{
                                background: "#0f172a",
                                borderRadius: "10px",
                                padding: "15px",
                                borderLeft: "5px solid #38bdf8",
                            }}
                        >
                            <div
                                style={{
                                    fontWeight: "bold",
                                    marginBottom: "6px",
                                }}
                            >
                                {event.type}
                            </div>

                            <div
                                style={{
                                    color: "#cbd5e1",
                                    marginBottom: "8px",
                                }}
                            >
                                {event.message}
                            </div>

                            <div
                                style={{
                                    color: "#64748b",
                                    fontSize: "12px",
                                }}
                            >
                                {event.time}
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}

export default LiveFeed;