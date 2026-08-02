import { useState } from "react";

export default function SettingsPage() {

    const [model, setModel] = useState("llama3.2:3b");

    const [autoResponse, setAutoResponse] = useState(true);

    const [notifications, setNotifications] = useState(true);

    return (

        <div>

            <div
                style={{
                    background:"#0f172a",
                    border:"1px solid #1e293b",
                    borderRadius:"18px",
                    padding:"25px",
                    marginBottom:"25px",
                }}
            >

                <h1>
                    ⚙ SOCPilot Settings
                </h1>

                <p
                    style={{
                        color:"#94a3b8",
                    }}
                >
                    Configure AI, automation and notification preferences.
                </p>

            </div>

            <div
                style={{
                    background:"#0f172a",
                    border:"1px solid #1e293b",
                    borderRadius:"16px",
                    padding:"30px",
                    display:"flex",
                    flexDirection:"column",
                    gap:"25px",
                    maxWidth:"700px",
                }}
            >

                <div>

                    <label>
                        AI Model
                    </label>

                    <br />

                    <select
                        value={model}
                        onChange={(e)=>
                            setModel(
                                e.target.value
                            )
                        }
                        style={{
                            marginTop:"10px",
                            padding:"12px",
                            width:"100%",
                        }}
                    >

                        <option>
                            llama3.2:3b
                        </option>

                        <option>
                            llama3.1:8b
                        </option>

                        <option>
                            mistral
                        </option>

                    </select>

                </div>

                <div>

                    <label>

                        <input
                            type="checkbox"
                            checked={autoResponse}
                            onChange={()=>
                                setAutoResponse(
                                    !autoResponse
                                )
                            }
                        />

                        {" "}
                        Enable Autonomous Response

                    </label>

                </div>

                <div>

                    <label>

                        <input
                            type="checkbox"
                            checked={notifications}
                            onChange={()=>
                                setNotifications(
                                    !notifications
                                )
                            }
                        />

                        {" "}
                        Enable Notifications

                    </label>

                </div>

                <button
                    style={{
                        width:"180px",
                        padding:"12px",
                        background:"#2563eb",
                        color:"white",
                        border:"none",
                        borderRadius:"10px",
                        cursor:"pointer",
                    }}
                >

                    Save Settings

                </button>

            </div>

        </div>

    );

}