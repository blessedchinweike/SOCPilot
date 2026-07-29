import {
    ResponsiveContainer,
    BarChart,
    Bar,
    XAxis,
    YAxis,
    Tooltip,
    CartesianGrid,
    Cell,
} from "recharts";

interface Props {
    mitre: {
        technique: string;
        count: number;
    }[];
}

const COLORS = [
    "#3b82f6",
    "#2563eb",
    "#1d4ed8",
    "#60a5fa",
    "#93c5fd",
];

function MitreChart({ mitre }: Props) {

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
                🎯 MITRE ATT&CK Techniques
            </h2>

            <ResponsiveContainer
                width="100%"
                height="88%"
            >

                <BarChart
                    data={mitre}
                    margin={{
                        top: 20,
                        right: 20,
                        left: 0,
                        bottom: 10,
                    }}
                >

                    <CartesianGrid
                        stroke="#334155"
                        strokeDasharray="3 3"
                        vertical={false}
                    />

                    <XAxis
                        dataKey="technique"

                        stroke="#94a3b8"

                        tickLine={false}

                        axisLine={false}

                        fontSize={13}
                    />

                    <YAxis
                        stroke="#94a3b8"

                        tickLine={false}

                        axisLine={false}

                        allowDecimals={false}
                    />

                    <Tooltip

                        cursor={{
                            fill: "rgba(255,255,255,.03)",
                        }}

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

                    <Bar
                        dataKey="count"

                        radius={[10, 10, 0, 0]}

                        animationDuration={1800}
                    >

                        {mitre.map((item, index) => (

                            <Cell
                                key={item.technique}
                                fill={
                                    COLORS[
                                        index %
                                        COLORS.length
                                    ]
                                }
                            />

                        ))}

                    </Bar>

                </BarChart>

            </ResponsiveContainer>

        </div>

    );

}

export default MitreChart;