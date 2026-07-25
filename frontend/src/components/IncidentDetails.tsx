import { useEffect, useState } from "react";

import api from "../services/api";

import type { Incident } from "../types/incident";
import type { Investigation } from "../types/investigation";
import type { ThreatIntel } from "../types/threatsIntel";


import ThreatIntelCard from "./ThreatIntelCard";
import IncidentCard from "./IncidentCard";
import InvestigationCard from "./InvestigationCard";
import TimelineCard from "./TimelineCard";
import AIChatCard from "./AIChatCard";


interface Props {
    incident: Incident | null;
}

function IncidentDetails({ incident }: Props) {
    const [investigation, setInvestigation] =
        useState<Investigation | null>(null);

    const [intel, setIntel] =
        useState<ThreatIntel | null>(null);

    const [loading, setLoading] =
        useState(false);

    useEffect(() => {
        if (!incident) {
            setInvestigation(null);
            setIntel(null);
            return;
        }

        const loadInvestigation = async () => {
            setLoading(true);

            try {
                const [investigationResponse, intelResponse] =
                    await Promise.all([
                        api.get<Investigation>(
                            `/investigation/${incident.incident_id}`
                        ),
                        api.get<ThreatIntel>(
                            `/threat-intel/${incident.source_ip}`
                        ),
                    ]);

                setInvestigation(investigationResponse.data);
                setIntel(intelResponse.data);
            } catch (error) {
                console.error(error);
                setInvestigation(null);
                setIntel(null);
            } finally {
                setLoading(false);
            }
        };

        loadInvestigation();
    }, [incident]);

    if (!incident) {
        return (
            <div
                style={{
                    marginTop: "30px",
                    padding: "30px",
                    borderRadius: "15px",
                    background: "#1e293b",
                    border: "1px solid #334155",
                }}
            >
                <h2>🤖 AI Investigation</h2>

                <p
                    style={{
                        marginTop: "20px",
                        color: "#94a3b8",
                    }}
                >
                    Select an incident to investigate.
                </p>
            </div>
        );
    }

    if (loading) {
        return (
            <div
                style={{
                    marginTop: "30px",
                    padding: "30px",
                    borderRadius: "15px",
                    background: "#1e293b",
                    border: "1px solid #334155",
                }}
            >
                <h2>🤖 AI Investigation</h2>

                <p
                    style={{
                        color: "#38bdf8",
                        marginTop: "20px",
                    }}
                >
                    🔍 SOCPilot AI is analysing the incident...
                </p>
            </div>
        );
    }

    if (!investigation) {
        return (
            <div
                style={{
                    marginTop: "30px",
                    padding: "30px",
                    borderRadius: "15px",
                    background: "#1e293b",
                    border: "1px solid #334155",
                }}
            >
                <h2>🤖 AI Investigation</h2>

                <p
                    style={{
                        color: "#ef4444",
                        marginTop: "20px",
                    }}
                >
                    Investigation unavailable.
                </p>
            </div>
        );
    }

    return (
    <div
        style={{
            display: "grid",
            gridTemplateColumns: "2fr 1fr",
            gap: "25px",
            marginTop: "30px",
            alignItems: "start",
        }}
    >
        <div>

            <IncidentCard
                incident={incident}
            />

            <InvestigationCard
                investigation={investigation}
            />

            <TimelineCard
                incidentId={incident.incident_id}
            />

            <AIChatCard
                incidentId={incident.incident_id}
            />

        </div>

        <div>

            {intel && (
                <ThreatIntelCard
                    intel={intel}
                />
            )}

        </div>

    </div>
);
}

export default IncidentDetails;