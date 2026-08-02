import { colors } from "../styles/theme";

export default function SeverityBadge({
    severity,
}: {
    severity: string;
}) {

    let color = colors.success;

    if (severity === "Critical")
        color = colors.danger;

    else if (severity === "High")
        color = "#fb923c";

    else if (severity === "Medium")
        color = colors.warning;

    return (

        <span

            style={{

                background: color,

                color: "white",

                padding: "6px 12px",

                borderRadius: 20,

                fontWeight: 700,

                fontSize: 12,

            }}

        >

            {severity}

        </span>

    );

}