import type { Evidence } from "../types/evidence";

interface Props {
    evidence: Evidence;
}

function CopyField({
    label,
    value,
}: {
    label: string;
    value: string;
}) {

    function copy() {
        navigator.clipboard.writeText(value);
    }

    return (

        <div
            style={{
                marginBottom: "18px",
            }}
        >

            <div
                style={{
                    color: "#94a3b8",
                    fontSize: "13px",
                    marginBottom: "6px",
                }}
            >
                {label}
            </div>

            <div
                style={{
                    display: "flex",
                    gap: "10px",
                    alignItems: "center",
                }}
            >

                <div
                    style={{
                        flex: 1,
                        background: "#0f172a",
                        padding: "12px",
                        borderRadius: "10px",
                        color: "#f8fafc",
                        fontFamily: "monospace",
                        wordBreak: "break-all",
                    }}
                >
                    {value}
                </div>

                <button
                    onClick={copy}
                    style={{
                        background: "#2563eb",
                        color: "white",
                        border: "none",
                        borderRadius: "8px",
                        padding: "10px 14px",
                        cursor: "pointer",
                    }}
                >
                    📋
                </button>

            </div>

        </div>

    );

}

function Card({
    title,
    children,
}: {
    title: string;
    children: React.ReactNode;
}) {

    return (

        <div
            style={{
                background: "#0f172a",
                borderRadius: "14px",
                padding: "20px",
                marginBottom: "20px",
            }}
        >

            <h3
                style={{
                    marginTop: 0,
                    color: "#38bdf8",
                }}
            >
                {title}
            </h3>

            {children}

        </div>

    );

}

function EvidenceCard({ evidence }: Props) {

    return (

        <div
            style={{
                background:
                    "linear-gradient(145deg,#1e293b,#111827)",

                borderRadius: "18px",

                border: "1px solid #334155",

                padding: "28px",

                boxShadow:
                    "0 12px 30px rgba(0,0,0,.35)",
            }}
        >

            <h2
                style={{
                    marginTop: 0,
                    color: "white",
                    marginBottom: "28px",
                }}
            >
                🔍 Digital Evidence
            </h2>

            <Card title="🖥 Endpoint">

                <CopyField
                    label="Hostname"
                    value={evidence.hostname}
                />

                <CopyField
                    label="Username"
                    value={evidence.username}
                />

                <CopyField
                    label="Source IP"
                    value={evidence.source_ip}
                />

                <CopyField
                    label="Destination IP"
                    value={evidence.destination_ip}
                />

            </Card>

            <Card title="⚙ Process">

                <CopyField
                    label="Process"
                    value={evidence.process}
                />

                <CopyField
                    label="Parent Process"
                    value={evidence.parent_process}
                />

                <CopyField
                    label="Command Line"
                    value={evidence.command}
                />

            </Card>

            <Card title="📄 File">

                <CopyField
                    label="Filename"
                    value={evidence.filename}
                />

                <CopyField
                    label="SHA256"
                    value={evidence.file_hash}
                />

            </Card>

            <Card title="🧬 Persistence">

                <CopyField
                    label="Registry Key"
                    value={evidence.registry_key}
                />

                <CopyField
                    label="Service"
                    value={evidence.service}
                />

            </Card>

        </div>

    );

}

export default EvidenceCard;