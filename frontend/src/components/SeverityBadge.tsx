interface Props {
    severity: string;
}

function SeverityBadge({ severity }: Props) {
    const colors = {
        critical: "#dc2626",
        high: "#ea580c",
        medium: "#ca8a04",
        low: "#16a34a",
    };

    const color =
        colors[
            severity.toLowerCase() as keyof typeof colors
        ] ?? "#64748b";

    return (
        <span
            style={{
                background: color,
                color: "white",
                padding: "8px 18px",
                borderRadius: "25px",
                fontWeight: "bold",
                letterSpacing: "1px",
                fontSize: "14px",
            }}
        >
            {severity.toUpperCase()}
        </span>
    );
}

export default SeverityBadge;