import type { ReactNode } from "react";

import Navbar from "./Navbar";

interface Props {
    children: ReactNode;
    lastUpdated: Date;
    onRefresh: () => void;
}

function Layout({
    children,
    lastUpdated,
    onRefresh,
}: Props) {
    return (
        <>
            <Navbar />

            <div
                style={{
                    background: "#0f172a",
                    minHeight: "100vh",
                    color: "white",
                    padding: "30px",
                }}
            >
                <div
                    style={{
                        display: "flex",
                        justifyContent: "space-between",
                        alignItems: "center",
                        marginBottom: "25px",
                    }}
                >
                    <div
                        style={{
                            color: "#94a3b8",
                            fontSize: "14px",
                        }}
                    >
                        Last Updated:{" "}
                        {lastUpdated.toLocaleTimeString()}
                    </div>

                    <button
                        onClick={onRefresh}
                        style={{
                            background: "#2563eb",
                            color: "white",
                            border: "none",
                            padding: "10px 18px",
                            borderRadius: "8px",
                            cursor: "pointer",
                            fontWeight: "bold",
                        }}
                    >
                        🔄 Refresh
                    </button>
                </div>

                {children}
            </div>
        </>
    );
}

export default Layout;