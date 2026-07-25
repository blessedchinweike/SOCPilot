import {
    BarChart,
    Bar,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
} from "recharts";

interface Props {
    data: {
        ip: string;
        alerts: number;
    }[];
}

export default function TopIPChart({ data }: Props) {
    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "15px",
                padding: "20px",
            }}
        >
            <h2>🌍 Top Source IPs</h2>

            <BarChart
                width={500}
                height={300}
                data={data}
            >
                <CartesianGrid strokeDasharray="3 3" />

                <XAxis dataKey="ip" />

                <YAxis />

                <Tooltip />

                <Bar
                    dataKey="alerts"
                    fill="#22c55e"
                    radius={[6, 6, 0, 0]}
                />
            </BarChart>
        </div>
    );
}