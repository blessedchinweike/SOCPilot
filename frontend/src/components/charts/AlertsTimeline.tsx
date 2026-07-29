import {
    ResponsiveContainer,
    LineChart,
    Line,
    XAxis,
    YAxis,
    Tooltip,
    CartesianGrid,
} from "recharts";

interface Props {
    data: {
        time: string;
        alerts: number;
    }[];
}

function AlertsTimeline({ data }: Props) {
    return (
        <div
            style={{
                background: "#0f172a",
                padding: 20,
                borderRadius: 12,
                height: 350,
            }}
        >
            <h3>Alerts Over Time</h3>

            <ResponsiveContainer width="100%" height="90%">
                <LineChart data={data}>
                    <CartesianGrid strokeDasharray="3 3" />

                    <XAxis dataKey="time" />

                    <YAxis />

                    <Tooltip />

                    <Line
                        type="monotone"
                        dataKey="alerts"
                        stroke="#38bdf8"
                        strokeWidth={3}
                        dot={{ r: 5 }}
                        activeDot={{ r: 8 }}
                    />
                </LineChart>
            </ResponsiveContainer>
        </div>
    );
}

export default AlertsTimeline;