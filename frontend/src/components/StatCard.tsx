import AnimatedNumber from "./AnimatedNumber";

interface Props {
    title: string;
    value: number;
}

function getCardColor(title: string) {
    if (title.includes("Critical")) return "#ef4444";

    if (title.includes("High")) return "#f97316";

    if (title.includes("Incident")) return "#3b82f6";

    return "#22c55e";
}

function getTrend(title: string) {
    if (title.includes("Critical"))
        return "High Priority";

    if (title.includes("High"))
        return "Monitor Closely";

    if (title.includes("Incident"))
        return "Active Cases";

    return "Monitoring";
}

function getIcon(title: string) {
    if (title.includes("Critical")) return "🚨";

    if (title.includes("High")) return "⚠️";

    if (title.includes("Incident")) return "🛡";

    return "📈";
}

function StatCard({ title, value }: Props) {

    const accent = getCardColor(title);

    return (

        <div
            style={{
                position: "relative",

                overflow: "hidden",

                borderRadius: "18px",

                padding: "26px",

                background:
                    "linear-gradient(145deg,#1e293b,#111827)",

                border: `1px solid ${accent}30`,

                boxShadow:
                    `0 12px 30px rgba(0,0,0,.35),
                     0 0 25px ${accent}20`,

                transition: "all .35s ease",

                cursor: "pointer",

                minHeight: "185px",
            }}

            onMouseEnter={(e) => {

                e.currentTarget.style.transform =
                    "translateY(-6px)";

                e.currentTarget.style.boxShadow =
                    `0 18px 40px rgba(0,0,0,.45),
                     0 0 40px ${accent}55`;

            }}

            onMouseLeave={(e) => {

                e.currentTarget.style.transform =
                    "translateY(0px)";

                e.currentTarget.style.boxShadow =
                    `0 12px 30px rgba(0,0,0,.35),
                     0 0 25px ${accent}20`;

            }}
        >

            {/* glowing background */}

            <div
                style={{
                    position: "absolute",

                    top: "-60px",

                    right: "-60px",

                    width: "140px",

                    height: "140px",

                    borderRadius: "50%",

                    background: accent,

                    opacity: .12,

                    filter: "blur(40px)",
                }}
            />

            {/* LIVE badge */}

            <div
                style={{
                    display: "flex",

                    justifyContent: "space-between",

                    alignItems: "center",

                    marginBottom: "20px",
                }}
            >

                <div
                    style={{
                        display: "flex",

                        alignItems: "center",

                        gap: "8px",

                        color: "#cbd5e1",

                        fontSize: "14px",
                    }}
                >

                    <span
                        style={{
                            width: "10px",

                            height: "10px",

                            borderRadius: "50%",

                            background: "#22c55e",

                            boxShadow:
                                "0 0 10px #22c55e",
                        }}
                    />

                    Live

                </div>

                <div
                    style={{
                        fontSize: "26px",
                    }}
                >
                    {getIcon(title)}
                </div>

            </div>

            {/* Title */}

            <div
                style={{
                    color: "#94a3b8",

                    fontSize: "15px",

                    letterSpacing: ".4px",
                }}
            >
                {title}
            </div>

            {/* Counter */}

            <div
                style={{
                    fontSize: "52px",

                    fontWeight: 800,

                    color: "white",

                    marginTop: "12px",

                    lineHeight: 1,
                }}
            >
                <AnimatedNumber value={value} />
            </div>

            {/* Bottom */}

            <div
                style={{
                    display: "flex",

                    justifyContent: "space-between",

                    alignItems: "center",

                    marginTop: "26px",
                }}
            >

                <div
                    style={{
                        color: "#cbd5e1",

                        fontSize: "14px",
                    }}
                >
                    {getTrend(title)}
                </div>

                <div
                    style={{
                        color: "#22c55e",

                        fontSize: "13px",

                        fontWeight: 600,
                    }}
                >
                    ▲ Live
                </div>

            </div>

        </div>

    );

}

export default StatCard;