interface Props {
    value: number;
}

function ConfidenceBar({ value }: Props) {
    return (
        <div
            style={{
                marginTop: "10px",
            }}
        >
            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    marginBottom: "8px",
                }}
            >
                <strong>Confidence</strong>

                <strong>{value}%</strong>
            </div>

            <div
                style={{
                    width: "100%",
                    height: "12px",
                    background: "#334155",
                    borderRadius: "20px",
                    overflow: "hidden",
                }}
            >
                <div
                    style={{
                        width: `${value}%`,
                        height: "100%",
                        background:
                            value > 90
                                ? "#22c55e"
                                : value > 70
                                ? "#f59e0b"
                                : "#ef4444",
                        transition: ".5s",
                    }}
                />
            </div>
        </div>
    );
}

export default ConfidenceBar;