import { useEffect, useRef, useState } from "react";

interface Message {
  role: "user" | "assistant";
  content: string;
}

export default function CopilotPage() {
  const [prompt, setPrompt] = useState("");
  const [loading, setLoading] = useState(false);

  const [messages, setMessages] = useState<Message[]>([
    {
      role: "assistant",
      content:
        "👋 Welcome to SOCPilot.\n\nAsk me about incidents, alerts, MITRE ATT&CK, investigations or recommendations.",
    },
  ]);

  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages]);

  async function askAI() {
    if (!prompt.trim()) return;

    const question = prompt;

    setMessages((m) => [
      ...m,
      {
        role: "user",
        content: question,
      },
    ]);

    setPrompt("");
    setLoading(true);

    try {
      const res = await fetch("http://localhost:8000/copilot/chat/stream", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          prompt: question,
        }),
      });

      const data = await res.json();

      setMessages((m) => [
        ...m,
        {
          role: "assistant",
          content:
            data.answer ??
            data.response ??
            "No response received.",
        },
      ]);
    } catch (err: any) {
      console.error(err);

      setMessages((m) => [
        ...m,
        {
          role: "assistant",
          content:
            err.response?.data?.detail ||
            err.response?.data?.error ||
            err.message ||
            "Unable to contact SOCPilot AI.",
        },
      ]);
    }

    setLoading(false);
  }

  return (
    <div
      style={{
        display: "flex",
        height: "88vh",
        gap: 20,
      }}
    >
      {/* Sidebar */}

      <div
        style={{
          width: 260,
          background: "#111827",
          borderRadius: 16,
          padding: 20,
          color: "white",
        }}
      >
        <h2>🧠 SOCPilot</h2>

        <p
          style={{
            color: "#94a3b8",
            fontSize: 14,
          }}
        >
          AI SOC Copilot
        </p>

        <hr
          style={{
            margin: "20px 0",
            borderColor: "#334155",
          }}
        />

        <b>Quick Prompts</b>

        <div
          style={{
            display: "flex",
            flexDirection: "column",
            gap: 10,
            marginTop: 15,
          }}
        >
          {[
            "Explain Incident #6",
            "Summarize today's incidents",
            "Recommend containment actions",
            "Explain MITRE T1059",
            "Top IOC indicators",
          ].map((item) => (
            <button
              key={item}
              onClick={() => setPrompt(item)}
              style={{
                background: "#1e293b",
                color: "white",
                border: "none",
                padding: 10,
                borderRadius: 10,
                cursor: "pointer",
                textAlign: "left",
              }}
            >
              {item}
            </button>
          ))}
        </div>
      </div>

      {/* Chat */}

      <div
        style={{
          flex: 1,
          display: "flex",
          flexDirection: "column",
          background: "#0f172a",
          borderRadius: 18,
        }}
      >
        <div
          style={{
            padding: 20,
            borderBottom: "1px solid #1e293b",
            color: "white",
            fontSize: 22,
            fontWeight: "bold",
          }}
        >
          💬 SOCPilot AI Copilot
        </div>

        {/* Messages */}

        <div
          style={{
            flex: 1,
            overflowY: "auto",
            padding: 25,
          }}
        >
          {messages.map((msg, index) => (
            <div
              key={index}
              style={{
                display: "flex",
                justifyContent:
                  msg.role === "user"
                    ? "flex-end"
                    : "flex-start",
                marginBottom: 20,
              }}
            >
              <div
                style={{
                  maxWidth: "75%",
                  padding: 16,
                  borderRadius: 16,
                  background:
                    msg.role === "user"
                      ? "#2563eb"
                      : "#1e293b",
                  color: "white",
                  whiteSpace: "pre-wrap",
                  lineHeight: 1.6,
                }}
              >
                {msg.content}
              </div>
            </div>
          ))}

          {loading && (
            <div
              style={{
                color: "#94a3b8",
              }}
            >
              🤖 SOCPilot is thinking...
            </div>
          )}

          <div ref={bottomRef} />
        </div>

        {/* Input */}

        <div
          style={{
            display: "flex",
            gap: 10,
            padding: 20,
            borderTop: "1px solid #1e293b",
          }}
        >
          <textarea
            value={prompt}
            onChange={(e) =>
              setPrompt(e.target.value)
            }
            placeholder="Ask SOCPilot..."
            style={{
              flex: 1,
              height: 70,
              resize: "none",
              padding: 14,
              borderRadius: 12,
              border: "1px solid #334155",
              background: "#111827",
              color: "white",
            }}
          />

          <button
            onClick={askAI}
            disabled={loading}
            style={{
              width: 120,
              border: "none",
              borderRadius: 12,
              background: "#2563eb",
              color: "white",
              fontWeight: "bold",
              cursor: "pointer",
            }}
          >
            {loading ? "..." : "Send"}
          </button>
        </div>
      </div>
    </div>
  );
}