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
    ips: {
        ip: string;
        alerts: number;
    }[];
}

const COLORS = [
    "#22c55e",
    "#16a34a",
    "#15803d",
    "#4ade80",
    "#86efac",
];

function TopIPChart({ ips }: Props) {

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

                height: "450px",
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
                🌍 Top Source IP Addresses
            </h2>

            <ResponsiveContainer
                width="100%"
                height="88%"
            >

                <BarChart
                    data={ips}
                    layout="vertical"
                    margin={{
                        top: 10,
                        right: 30,
                        left: 10,
                        bottom: 10,
                    }}
                >

                    <CartesianGrid
                        stroke="#334155"
                        strokeDasharray="3 3"
                        horizontal={true}
                        vertical={false}
                    />

                    <XAxis
                        type="number"
                        stroke="#94a3b8"
                        tickLine={false}
                        axisLine={false}
                        allowDecimals={false}
                    />

                    <YAxis
                        type="category"
                        dataKey="ip"
                        stroke="#94a3b8"
                        tickLine={false}
                        axisLine={false}
                        width={150}
                        fontSize={13}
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
                        dataKey="alerts"
                        radius={[0, 10, 10, 0]}
                        animationDuration={1800}
                    >

                        {ips.map((item, index) => (

                            <Cell
                                key={item.ip}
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

export default TopIPChart;