import {
    ResponsiveContainer,
    PieChart,
    Pie,
} from "recharts";

function TestChart() {
    const data = [
        { name: "A", value: 40 },
        { name: "B", value: 60 },
    ];

    return (
        <div
            style={{
                background: "#1e293b",
                borderRadius: "12px",
                padding: "20px",
                height: "350px",
            }}
        >
            <h2>Test Chart</h2>

            <ResponsiveContainer width="100%" height="90%">
                <PieChart>
                    <Pie
                        data={data}
                        dataKey="value"
                        outerRadius={100}
                    />
                </PieChart>
            </ResponsiveContainer>
        </div>
    );
}

export default TestChart;