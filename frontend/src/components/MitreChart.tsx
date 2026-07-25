import {
    ResponsiveContainer,
    BarChart,
    Bar,
    XAxis,
    YAxis,
    Tooltip,
} from "recharts";

interface Props {
    mitre: {
        technique: string;
        count: number;
    }[];
}

function MitreChart({ mitre }: Props) {
    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "12px",
                padding: "20px",
                height: "350px",
            }}
        >
            <h2>MITRE ATT&CK Techniques</h2>

            <ResponsiveContainer width="100%" height="90%">
                <BarChart data={mitre}>
                    <XAxis dataKey="technique" />
                    <YAxis />
                    <Tooltip />
                    <Bar dataKey="count" />
                </BarChart>
            </ResponsiveContainer>
        </div>
    );
}

export default MitreChart;