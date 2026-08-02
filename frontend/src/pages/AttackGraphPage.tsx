import { useEffect, useState } from "react";

import ReactFlow, {
    Background,
    Controls,
    MiniMap,
    MarkerType,
} from "reactflow";

import "reactflow/dist/style.css";

import api from "../services/api";

export default function AttackGraphPage() {

    const [nodes, setNodes] = useState([]);

    const [edges, setEdges] = useState([]);

    useEffect(() => {

        loadGraph();

    }, []);

    async function loadGraph() {

        const response =
            await api.get("/attack-graph/");

        const graphNodes =
            response.data.nodes.map(
                (node: any, index: number) => ({

                    id: node.id,

                    data: {

                        label: (
                            <div
                                style={{
                                    textAlign: "center",
                                }}
                            >
                                <strong>{node.label}</strong>

                                <br />

                                <small
                                    style={{
                                        color: "#94a3b8",
                                    }}
                                >
                                    {node.technique}
                                </small>
                            </div>
                        ),

                    },

                    position: {

                        x: index * 280,

                        y: 120,

                    },

                    style: {

                        background: "#0f172a",

                        color: "white",

                        border: "2px solid #38bdf8",

                        borderRadius: "12px",

                        width: 220,

                        padding: 10,

                        fontSize: 14,

                        boxShadow:
                            "0 0 20px rgba(56,189,248,.35)",

                    },

                })
            );

        const graphEdges =
            response.data.edges.map(
                (edge: any) => ({

                    id:
                        `${edge.source}-${edge.target}`,

                    source: edge.source,

                    target: edge.target,

                    animated: true,

                    markerEnd: {

                        type: MarkerType.ArrowClosed,

                    },

                    style: {

                        stroke: "#38bdf8",

                        strokeWidth: 2,

                    },

                })
            );

        setNodes(graphNodes);

        setEdges(graphEdges);

    }

    return (

        <div
            style={{
                height: "90vh",
                background: "#020617",
                borderRadius: "18px",
                overflow: "hidden",
                border: "1px solid #1e293b",
            }}
        >

            <div
                style={{
                    padding: "20px",
                    borderBottom:
                        "1px solid #1e293b",
                }}
            >

                <h2
                    style={{
                        margin: 0,
                    }}
                >
                    🧬 MITRE ATT&CK Graph
                </h2>

                <p
                    style={{
                        color: "#94a3b8",
                        marginTop: 8,
                    }}
                >
                    Visual attack chain generated from correlated incidents
                </p>

            </div>

            <ReactFlow
                nodes={nodes}
                edges={edges}
                fitView
            >

                <MiniMap
                    pannable
                    zoomable
                />

                <Controls />

                <Background
                    color="#334155"
                    gap={20}
                />

            </ReactFlow>

        </div>

    );

}