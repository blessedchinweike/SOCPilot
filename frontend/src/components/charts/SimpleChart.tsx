import { PieChart, Pie } from "recharts";

export default function SimpleChart() {
    const data = [
        { name: "Critical", value: 33 },
        { name: "High", value: 39 },
        { name: "Medium", value: 29 },
    ];

    return (
        <PieChart width={400} height={300}>
            <Pie
                data={data}
                dataKey="value"
                nameKey="name"
            />
        </PieChart>
    );
}