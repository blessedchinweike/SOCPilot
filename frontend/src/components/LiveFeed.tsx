import { useEffect, useState } from "react";

interface FeedEvent {

    id: number;

    icon: string;

    message: string;

    time: string;

}

function LiveFeed() {

    const [events, setEvents] =
        useState<FeedEvent[]>([]);

    useEffect(() => {

        const demoEvents: FeedEvent[] = [

            {
                id: 1,
                icon: "🚨",
                message:
                    "SSH Brute Force detected from 192.168.1.120",
                time: "Just now",
            },

            {
                id: 2,
                icon: "🤖",
                message:
                    "AI completed incident investigation",
                time: "1 min ago",
            },

            {
                id: 3,
                icon: "🌍",
                message:
                    "Threat Intelligence updated reputation score",
                time: "3 mins ago",
            },

            {
                id: 4,
                icon: "⚡",
                message:
                    "Automation Playbook executed successfully",
                time: "5 mins ago",
            },

            {
                id: 5,
                icon: "🛡",
                message:
                    "New MITRE ATT&CK technique mapped",
                time: "7 mins ago",
            },

        ];

        setEvents(demoEvents);

    }, []);

    return (

        <div
            style={{
                background: "#1e293b",

                borderRadius: "15px",

                padding: "25px",

                border: "1px solid #334155",
            }}
        >

            <h2>

                📡 Live Activity Feed

            </h2>

            <div
                style={{
                    marginTop: "25px",

                    display: "flex",

                    flexDirection: "column",

                    gap: "18px",
                }}
            >

                {events.map((event) => (

                    <div
                        key={event.id}
                        style={{
                            display: "flex",

                            justifyContent:
                                "space-between",

                            alignItems: "center",

                            background: "#0f172a",

                            padding: "16px",

                            borderRadius: "10px",
                        }}
                    >

                        <div>

                            <span
                                style={{
                                    marginRight: "10px",
                                }}
                            >

                                {event.icon}

                            </span>

                            {event.message}

                        </div>

                        <div
                            style={{
                                color: "#94a3b8",

                                fontSize: "13px",
                            }}
                        >

                            {event.time}

                        </div>

                    </div>

                ))}

            </div>

        </div>

    );

}

export default LiveFeed;