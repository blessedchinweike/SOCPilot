import { NavLink } from "react-router-dom";


interface Props {
    children: React.ReactNode;
}


function Layout({ children }: Props) {


    const menu = [

        {
            name: "Dashboard",
            path: "/",
            icon: "📊",
        },

        {
            name: "Incident Queue",
            path: "/incidents",
            icon: "🚨",
        },

        {
            name: "Investigation",
            path: "/investigation",
            icon: "🔍",
        },

        {
            name: "AI Copilot",
            path: "/copilot",
            icon: "🤖",
        },

        {
            name: "Threat Intelligence",
            path: "/threat-intel",
            icon: "🌍",
        },

        {
            name: "Automation",
            path: "/automation",
            icon: "⚡",
        },

        {
            name: "Reports",
            path: "/reports",
            icon: "📑",
        },

        {
            name: "Settings",
            path: "/settings",
            icon: "⚙️",
        },

    ];



    return (

        <div
            style={{
                display: "flex",
                minHeight: "100vh",
                background: "#020617",
                color: "#f8fafc",
            }}
        >


            {/* SIDEBAR */}

            <aside
                style={{
                    width: "280px",
                    background: "#0f172a",
                    borderRight:
                        "1px solid #1e293b",
                    padding: "25px 20px",
                    position: "fixed",
                    top: 0,
                    bottom: 0,
                    left: 0,
                }}
            >


                {/* BRAND */}

                <div
                    style={{
                        marginBottom: "40px",
                    }}
                >

                    <h1
                        style={{
                            margin: 0,
                            fontSize: "30px",
                            color: "#38bdf8",
                            fontWeight: 800,
                        }}
                    >
                        🛡 SOCPilot
                    </h1>


                    <p
                        style={{
                            marginTop: "8px",
                            color: "#94a3b8",
                            fontSize: "13px",
                        }}
                    >
                        AI Powered Security Operations Center
                    </p>

                </div>




                {/* NAVIGATION */}

                <nav
                    style={{
                        display: "flex",
                        flexDirection: "column",
                        gap: "10px",
                    }}
                >

                    {
                        menu.map((item)=>(

                            <NavLink

                                key={item.path}

                                to={item.path}

                                style={({isActive})=>({

                                    display: "flex",

                                    alignItems: "center",

                                    gap: "14px",

                                    padding:
                                        "14px 16px",

                                    borderRadius:
                                        "12px",

                                    textDecoration:
                                        "none",

                                    fontSize:
                                        "15px",

                                    fontWeight:
                                        isActive
                                        ? 700
                                        : 500,

                                    color:
                                        isActive
                                        ? "#ffffff"
                                        : "#94a3b8",


                                    background:
                                        isActive
                                        ? "#2563eb"
                                        : "transparent",


                                    transition:
                                        "0.25s",

                                })}

                            >

                                <span
                                    style={{
                                        fontSize:"20px",
                                    }}
                                >
                                    {item.icon}
                                </span>


                                {item.name}


                            </NavLink>


                        ))
                    }


                </nav>





                {/* SYSTEM STATUS */}

                <div

                    style={{
                        position:"absolute",
                        bottom:"25px",
                        left:"20px",
                        right:"20px",
                        background:"#1e293b",
                        border:
                            "1px solid #334155",
                        borderRadius:"14px",
                        padding:"16px",
                    }}

                >


                    <div
                        style={{
                            color:"#22c55e",
                            fontWeight:"bold",
                            marginBottom:"6px",
                        }}
                    >
                        🟢 System Online
                    </div>


                    <div
                        style={{
                            color:"#94a3b8",
                            fontSize:"13px",
                        }}
                    >
                        Ollama AI Connected
                    </div>


                    <div
                        style={{
                            color:"#64748b",
                            fontSize:"12px",
                            marginTop:"6px",
                        }}
                    >
                        llama3.2:3b
                    </div>


                </div>


            </aside>





            {/* MAIN CONTENT */}

            <main

                style={{

                    marginLeft:"280px",

                    flex:1,

                    padding:"30px",

                    minHeight:"100vh",

                }}

            >

                {children}


            </main>



        </div>

    );

}



export default Layout;