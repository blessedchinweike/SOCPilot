import { Bell, RefreshCw, Search } from "lucide-react";

function Navbar() {
    return (
        <header
            style={{
                height: "75px",

                background: "#020617",

                borderBottom: "1px solid #1e293b",

                display: "flex",

                alignItems: "center",

                justifyContent: "space-between",

                padding: "0 30px",
            }}
        >
            <div
                style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "15px",
                }}
            >
                <Search size={18} />

                <input
                    placeholder="Search incidents..."
                    style={{
                        background: "#0f172a",

                        border: "1px solid #334155",

                        borderRadius: "8px",

                        padding: "10px 15px",

                        color: "white",

                        width: "350px",

                        outline: "none",
                    }}
                />
            </div>

            <div
                style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "20px",
                }}
            >
                <RefreshCw
                    style={{
                        cursor: "pointer",
                    }}
                />

                <Bell
                    style={{
                        cursor: "pointer",
                    }}
                />

                <div
                    style={{
                        width: "42px",

                        height: "42px",

                        borderRadius: "50%",

                        background: "#2563eb",

                        display: "flex",

                        alignItems: "center",

                        justifyContent: "center",

                        fontWeight: "bold",
                    }}
                >
                    BC
                </div>
            </div>
        </header>
    );
}

export default Navbar;