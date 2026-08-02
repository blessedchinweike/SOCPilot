import { Bot } from "lucide-react";
import { NavLink } from "react-router-dom";

const menu = [
    {
        icon: "📊",
        title: "Dashboard",
        path: "/",
    },
    {
        icon: "🚨",
        title: "Incidents",
        path: "/incidents",
    },
    {
        name: "AI Copilot",
        icon: Bot,
        path: "/copilot",
    },
    {
        icon: "🧬",
        title: "Attack Graph",
        path: "/attack-graph",
    },
    {
        icon: "🧠",
        title: "Investigation",
        path: "/investigation",
    },
    {
        icon: "⚡",
        title: "Investigation",
        path: "/investigation",
    },
    {
        icon: "⚡",
        title: "Automation",
        path: "/automation",
    },
    {
        icon: "🌍",
        title: "Threat Intelligence",
        path: "/threat-intel",
    },
    {
        icon: "📄",
        title: "Reports",
        path: "/reports",
    },
    {
        icon: "⚙",
        title: "Settings",
        path: "/settings",
    },
];

function renderMenuIcon(icon: string | typeof Bot) {
    if (typeof icon === "string") {
        return (
            <span
                style={{
                    fontSize: "22px",
                }}
            >
                {icon}
            </span>
        );
    }

    const IconComponent = icon;
    return <IconComponent size={22} color="currentColor" />;
}

function Sidebar() {
    return (
        <aside
            style={{
                width: "270px",
                background: "#020617",
                borderRight: "1px solid #1e293b",
                display: "flex",
                flexDirection: "column",
                justifyContent: "space-between",
            }}
        >
            <div>

                <div
                    style={{
                        padding: "30px",
                        borderBottom: "1px solid #1e293b",
                    }}
                >
                    <h1
                        style={{
                            margin: 0,
                            color: "#38bdf8",
                            fontSize: "30px",
                        }}
                    >
                        🛡 SOCPilot
                    </h1>

                    <p
                        style={{
                            color: "#94a3b8",
                            marginTop: "8px",
                            fontSize: "13px",
                        }}
                    >
                        AI Security Operations Center
                    </p>
                </div>

                <nav
                    style={{
                        padding: "20px",
                    }}
                >
                    {menu.map((item) => (
                        <NavLink
                            key={item.path}
                            to={item.path}
                            style={({ isActive }) => ({
                                display: "flex",
                                alignItems: "center",
                                gap: "15px",

                                padding: "15px",

                                marginBottom: "10px",

                                borderRadius: "12px",

                                textDecoration: "none",

                                color: isActive
                                    ? "#38bdf8"
                                    : "#cbd5e1",

                                background: isActive
                                    ? "#1e293b"
                                    : "transparent",

                                transition: "all .25s ease",

                                fontWeight: 600,
                            })}
                        >
                            {renderMenuIcon(item.icon)}

                            {item.title ?? item.name}
                        </NavLink>
                    ))}
                </nav>
            </div>

            <div
                style={{
                    padding: "20px",
                    borderTop: "1px solid #1e293b",
                }}
            >
                <div
                    style={{
                        background: "#0f172a",
                        padding: "18px",
                        borderRadius: "12px",
                    }}
                >
                    <div
                        style={{
                            fontWeight: "bold",
                        }}
                    >
                        👤 Blessed Chinweike
                    </div>

                    <div
                        style={{
                            color: "#94a3b8",
                            marginTop: "5px",
                            fontSize: "13px",
                        }}
                    >
                        Security Analyst
                    </div>

                    <div
                        style={{
                            marginTop: "15px",
                            fontSize: "12px",
                            color: "#22c55e",
                        }}
                    >
                        ● System Online
                    </div>
                </div>
            </div>
        </aside>
    );
}

export default Sidebar;