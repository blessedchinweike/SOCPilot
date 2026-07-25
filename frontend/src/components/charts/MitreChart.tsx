import {
    BarChart,
    Bar,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
} from "recharts";

interface Props {
    mitre: {
        technique: string;
        count: number;
    }[];
}

export default function MitreChart({ mitre }: Props) {
    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "15px",
                padding: "20px",
            }}
        >
            <h2>🎯 MITRE ATT&CK</h2>

            <BarChart
                width={500}
                height={300}
                data={mitre}
            >
                <CartesianGrid strokeDasharray="3 3" />

                <XAxis dataKey="technique" />

                <YAxis />

                <Tooltip />

                <Bar
                    dataKey="count"
                    fill="#3b82f6"
                    radius={[6, 6, 0, 0]}
                />
            </BarChart>
        </div>
    );
}