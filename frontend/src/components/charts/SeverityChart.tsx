import {
    PieChart,
    Pie,
    Cell,
    Tooltip,
    Legend,
} from "recharts";

interface Props {
    severity: {
        critical: number;
        high: number;
        medium: number;
        low: number;
    };
}

const COLORS = [
    "#dc2626",
    "#ea580c",
    "#ca8a04",
    "#16a34a",
];

export default function SeverityChart({ severity }: Props) {
    const data = [
        { name: "Critical", value: severity.critical },
        { name: "High", value: severity.high },
        { name: "Medium", value: severity.medium },
        { name: "Low", value: severity.low },
    ];

    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "15px",
                padding: "20px",
            }}
        >
            <h2>🚨 Alert Severity</h2>

            <PieChart width={450} height={300}>
                <Pie
                    data={data}
                    dataKey="value"
                    nameKey="name"
                    cx="50%"
                    cy="50%"
                    outerRadius={100}
                    label
                >
                    {data.map((_, index) => (
                        <Cell
                            key={index}
                            fill={COLORS[index]}
                        />
                    ))}
                </Pie>

                <Tooltip />
                <Legend />
            </PieChart>
        </div>
    );
}