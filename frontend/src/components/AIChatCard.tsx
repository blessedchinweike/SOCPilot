import { useEffect, useRef, useState } from "react";

interface Props {
    incidentId: number;
}

interface Message {
    sender: "user" | "assistant";
    text: string;
}

function AIChatCard({ incidentId }: Props) {
    const [messages, setMessages] = useState<Message[]>([
        {
            sender: "assistant",
            text: "Hello 👋 I'm SOCPilot AI. Ask me anything about this incident.",
        },
    ]);

    const [question, setQuestion] = useState("");

    const [loading, setLoading] = useState(false);

    const bottomRef = useRef<HTMLDivElement>(null);

    useEffect(() => {
        bottomRef.current?.scrollIntoView({
            behavior: "smooth",
        });
    }, [messages]);

    const sendQuestion = async (
        presetQuestion?: string
    ) => {
        const text = presetQuestion ?? question;

        if (!text.trim() || loading) return;

        setQuestion("");

        setMessages((prev) => [
            ...prev,
            {
                sender: "user",
                text,
            },
            {
                sender: "assistant",
                text: "",
            },
        ]);

        setLoading(true);

        try {
            const response = await fetch(
                "http://127.0.0.1:8000/copilot/chat/stream",
                {
                    method: "POST",
                    headers: {
                        "Content-Type":
                            "application/json",
                    },
                    body: JSON.stringify({
                        incident_id: incidentId,
                        question: text,
                    }),
                }
            );

            if (!response.ok) {
                throw new Error(
                    "Unable to reach SOCPilot."
                );
            }

            if (!response.body) {
                throw new Error(
                    "Streaming unavailable."
                );
            }

            const reader =
                response.body.getReader();

            const decoder =
                new TextDecoder();

            let answer = "";

            while (true) {
                const { done, value } =
                    await reader.read();

                if (done) break;

                answer += decoder.decode(
                    value,
                    {
                        stream: true,
                    }
                );

                setMessages((prev) => {
                    const updated = [...prev];

                    updated[
                        updated.length - 1
                    ] = {
                        sender: "assistant",
                        text: answer,
                    };

                    return updated;
                });
            }
        } catch (error) {
            console.error(error);

            setMessages((prev) => {
                const updated = [...prev];

                updated[
                    updated.length - 1
                ] = {
                    sender: "assistant",
                    text: "❌ Unable to contact SOCPilot AI.",
                };

                return updated;
            });
        } finally {
            setLoading(false);
        }
    };

    const quickQuestions = [
        "Why is this incident Medium severity?",
        "Explain the MITRE ATT&CK technique.",
        "Recommend containment actions.",
        "Generate an executive summary.",
    ];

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
                🤖 SOCPilot Copilot
            </h2>

            <div
                style={{
                    background: "#0f172a",
                    borderRadius: "12px",
                    padding: "20px",
                    minHeight: "350px",
                    maxHeight: "450px",
                    overflowY: "auto",
                    display: "flex",
                    flexDirection: "column",
                    gap: "15px",
                }}
            >
                {messages.map((message, index) => (
                    <div
                        key={index}
                        style={{
                            display: "flex",
                            flexDirection: "column",
                            alignSelf:
                                message.sender ===
                                "user"
                                    ? "flex-end"
                                    : "flex-start",
                            maxWidth: "80%",
                        }}
                    >
                        <div
                            style={{
                                fontWeight: "bold",
                                marginBottom: "6px",
                                color:
                                    message.sender ===
                                    "user"
                                        ? "#60a5fa"
                                        : "#22c55e",
                            }}
                        >
                            {message.sender ===
                            "user"
                                ? "🧑 Analyst"
                                : "🤖 SOCPilot"}
                        </div>

                        <div
                            style={{
                                background:
                                    message.sender ===
                                    "user"
                                        ? "#2563eb"
                                        : "#111827",
                                color: "white",
                                padding:
                                    "12px 18px",
                                borderRadius:
                                    "18px",
                                lineHeight: 1.7,
                                whiteSpace:
                                    "pre-wrap",
                            }}
                        >
                            {message.text ||
                                (loading &&
                                index ===
                                    messages.length -
                                        1
                                    ? "▋"
                                    : "")}
                        </div>
                    </div>
                ))}

                <div ref={bottomRef} />
            </div>

            <div
                style={{
                    display: "flex",
                    gap: "10px",
                    marginTop: "20px",
                }}
            >
                <input
                    value={question}
                    onChange={(e) =>
                        setQuestion(
                            e.target.value
                        )
                    }
                    onKeyDown={(e) => {
                        if (
                            e.key === "Enter" &&
                            !loading
                        ) {
                            sendQuestion();
                        }
                    }}
                    placeholder="Ask SOCPilot about this incident..."
                    disabled={loading}
                    style={{
                        flex: 1,
                        padding: "12px",
                        borderRadius: "10px",
                        border:
                            "1px solid #334155",
                        background:
                            "#0f172a",
                        color: "white",
                        outline: "none",
                    }}
                />

                <button
                    onClick={() =>
                        sendQuestion()
                    }
                    disabled={loading}
                    style={{
                        padding:
                            "12px 24px",
                        borderRadius:
                            "10px",
                        border: "none",
                        cursor: loading
                            ? "not-allowed"
                            : "pointer",
                        background:
                            loading
                                ? "#475569"
                                : "#2563eb",
                        color: "white",
                        fontWeight:
                            "bold",
                        minWidth: "110px",
                    }}
                >
                    {loading
                        ? "Thinking..."
                        : "Send"}
                </button>
            </div>

            <div
                style={{
                    display: "flex",
                    flexWrap: "wrap",
                    gap: "10px",
                    marginTop: "20px",
                }}
            >
                {quickQuestions.map((q) => (
                    <button
                        key={q}
                        onClick={() =>
                            sendQuestion(q)
                        }
                        disabled={loading}
                        style={{
                            background:
                                "#0f172a",
                            color: "#cbd5e1",
                            border:
                                "1px solid #334155",
                            borderRadius:
                                "20px",
                            padding:
                                "8px 15px",
                            cursor: loading
                                ? "not-allowed"
                                : "pointer",
                        }}
                    >
                        {q}
                    </button>
                ))}
            </div>
        </div>
    );
}

export default AIChatCard;