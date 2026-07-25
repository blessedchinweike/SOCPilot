import {
    PieChart,
    Pie,
    Cell,
    Tooltip,
    ResponsiveContainer,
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
    "#f97316",
    "#eab308",
    "#22c55e",
];

function SeverityChart({ severity }: Props) {
    const chartData = [
        { name: "Critical", value: severity.critical },
        { name: "High", value: severity.high },
        { name: "Medium", value: severity.medium },
        { name: "Low", value: severity.low },
    ];

    return (
        <div
            style={{
                backgroundColor: "#1e293b",
                borderRadius: "12px",
                padding: "20px",
                height: "350px",
                color: "white",
            }}
        >
            <h2>Alert Severity</h2>

            <ResponsiveContainer width="100%" height={280}>
                <PieChart>
                    <Pie
                        data={chartData}
                        cx="50%"
                        cy="50%"
                        outerRadius={90}
                        dataKey="value"
                        nameKey="name"
                        label
                    >
                        {chartData.map((_, index) => (
                            <Cell
                                key={`cell-${index}`}
                                fill={COLORS[index % COLORS.length]}
                            />
                        ))}
                    </Pie>

                    <Tooltip />
                    <Legend />
                </PieChart>
            </ResponsiveContainer>
        </div>
    );
}

export default SeverityChart;