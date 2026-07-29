interface TimelineEvent {
    title: string;
    time: string;
    icon: string;
    color: string;
}

interface Props {
    events: TimelineEvent[];
}

function TimelineFlow({ events }: Props) {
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
                    marginBottom: 30,
                }}
            >
                📈 Incident Timeline
            </h2>

            {events.map((event, index) => (
                <div
                    key={index}
                    style={{
                        display: "flex",
                        alignItems: "flex-start",
                        marginBottom: 30,
                    }}
                >
                    <div
                        style={{
                            display: "flex",
                            flexDirection: "column",
                            alignItems: "center",
                            marginRight: 20,
                        }}
                    >
                        <div
                            style={{
                                width: 46,
                                height: 46,
                                borderRadius: "50%",
                                background: event.color,
                                display: "flex",
                                justifyContent: "center",
                                alignItems: "center",
                                fontSize: 22,
                            }}
                        >
                            {event.icon}
                        </div>

                        {index < events.length - 1 && (
                            <div
                                style={{
                                    width: 3,
                                    height: 55,
                                    background: "#334155",
                                }}
                            />
                        )}
                    </div>

                    <div>
                        <div
                            style={{
                                fontWeight: "bold",
                                fontSize: 17,
                            }}
                        >
                            {event.title}
                        </div>

                        <div
                            style={{
                                color: "#94a3b8",
                                marginTop: 5,
                            }}
                        >
                            {event.time}
                        </div>
                    </div>
                </div>
            ))}
        </div>
    );
}

export default TimelineFlow;