import {
    PieChart,
    Pie,
    Cell,
    Tooltip,
    Legend,
    ResponsiveContainer,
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
    "#ef4444",
    "#f97316",
    "#facc15",
    "#22c55e",
];

function SeverityChart({ severity }: Props) {

    const data = [

        {
            name: "Critical",
            value: severity.critical,
        },

        {
            name: "High",
            value: severity.high,
        },

        {
            name: "Medium",
            value: severity.medium,
        },

        {
            name: "Low",
            value: severity.low,
        },

    ];

    return (

        <div
            style={{
                background:
                    "linear-gradient(145deg,#1e293b,#111827)",

                borderRadius: "18px",

                padding: "24px",

                border: "1px solid #334155",

                boxShadow:
                    "0 12px 30px rgba(0,0,0,.35)",

                height: "420px",
            }}
        >

            <h2
                style={{
                    color: "white",

                    marginTop: 0,

                    marginBottom: "20px",

                    fontSize: "22px",
                }}
            >
                🚨 Severity Distribution
            </h2>

            <ResponsiveContainer
                width="100%"
                height="90%"
            >

                <PieChart>

                    <Pie
                        data={data}

                        dataKey="value"

                        nameKey="name"

                        cx="50%"

                        cy="45%"

                        innerRadius={70}

                        outerRadius={120}

                        paddingAngle={4}

                        animationDuration={1200}

                        label={({ percent }) =>
                            `${(percent * 100).toFixed(0)}%`
                        }

                        labelLine={false}
                    >

                        {data.map((entry, index) => (

                            <Cell
                                key={entry.name}
                                fill={COLORS[index]}
                                stroke="#0f172a"
                                strokeWidth={2}
                            />

                        ))}

                    </Pie>

                    <Tooltip

                        contentStyle={{

                            background: "#0f172a",

                            border: "1px solid #334155",

                            borderRadius: "12px",

                            color: "white",

                        }}

                        itemStyle={{

                            color: "white",

                        }}

                    />

                    <Legend

                        verticalAlign="bottom"

                        iconType="circle"

                        wrapperStyle={{

                            color: "#cbd5e1",

                            paddingTop: "15px",

                        }}

                    />

                </PieChart>

            </ResponsiveContainer>

        </div>

    );

}

export default SeverityChart;