import { colors } from "../styles/theme";

export default function StatusBadge({
    status,
}: {
    status: string;
}) {

    const color =
        status === "Open"
            ? colors.danger
            : colors.success;

    return (

        <span

            style={{

                background: color,

                color: "white",

                padding: "6px 12px",

                borderRadius: 20,

                fontSize: 12,

                fontWeight: 700,

            }}

        >

            {status}

        </span>

    );

}