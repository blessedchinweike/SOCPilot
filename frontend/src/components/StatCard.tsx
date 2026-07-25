interface Props {
    title: string;
    value: number;
}

function getCardColor(title: string) {
    if (title.includes("Critical")) return "#dc2626";

    if (title.includes("High")) return "#ea580c";

    if (title.includes("Incident")) return "#2563eb";

    return "#16a34a";
}

function getTrend(title: string) {
    if (title.includes("Critical"))
        return "🔴 High Priority";

    if (title.includes("High"))
        return "🟠 Monitor Closely";

    if (title.includes("Incident"))
        return "🛡 Active Cases";

    return "📈 Monitoring";
}

function StatCard({ title, value }: Props) {
    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "16px",
                padding: "24px",
                borderLeft: `6px solid ${getCardColor(title)}`,
                boxShadow: "0 10px 20px rgba(0,0,0,.25)",
                transition: "0.3s",
            }}
        >
            <div
                style={{
                    color: "#94a3b8",
                    fontSize: "15px",
                    marginBottom: "12px",
                }}
            >
                {title}
            </div>

            <div
                style={{
                    fontSize: "44px",
                    fontWeight: "bold",
                    color: "white",
                }}
            >
                {value}
            </div>

            <div
                style={{
                    marginTop: "18px",
                    color: "#cbd5e1",
                    fontSize: "14px",
                }}
            >
                {getTrend(title)}
            </div>
        </div>
    );
}

export default StatCard;