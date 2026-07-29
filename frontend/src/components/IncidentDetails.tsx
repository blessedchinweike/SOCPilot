import { useEffect, useState } from "react";

import api from "../services/api";

import type { Incident } from "../types/incident";
import type { Investigation } from "../types/investigation";
import type { ThreatIntel } from "../types/threatsIntel";
import type { Evidence } from "../types/evidence";

import IncidentOverviewCard from "./IncidentOverviewCard";
import InvestigationCard from "./InvestigationCard";
import AIChatCard from "./AIChatCard";
import TimelineCard from "./TimelineCard";
import AutomationCard from "./AutomationCard";
import NotesCard from "./NotesCard";
import ThreatIntelCard from "./ThreatIntelCard";
import EvidenceCard from "./EvidenceCard";

interface Props {
    incident: Incident | null;
}

function IncidentDetails({ incident }: Props) {

    const [investigation, setInvestigation] =
        useState<Investigation | null>(null);

    const [intel, setIntel] =
        useState<ThreatIntel | null>(null);

    const [evidence, setEvidence] =
        useState<Evidence | null>(null);

    const [loading, setLoading] =
        useState(false);

    useEffect(() => {

        if (!incident) {

            setInvestigation(null);
            setIntel(null);
            setEvidence(null);

            return;
        }

        const loadWorkspace = async () => {

            setLoading(true);

            try {

                const [
                    investigationResponse,
                    intelResponse,
                    evidenceResponse,
                ] = await Promise.all([

                    api.get<Investigation>(
                        `/investigation/${incident.incident_id}`
                    ),

                    api.get<ThreatIntel>(
                        `/threat-intel/${incident.source_ip}`
                    ),

                    api.get<Evidence>(
                        `/evidence/${incident.incident_id}`
                    ),

                ]);

                setInvestigation(
                    investigationResponse.data
                );

                setIntel(
                    intelResponse.data
                );

                setEvidence(
                    evidenceResponse.data
                );

            } catch (error) {

                console.error(error);

                setInvestigation(null);
                setIntel(null);
                setEvidence(null);

            } finally {

                setLoading(false);

            }

        };

        loadWorkspace();

    }, [incident]);

    if (!incident) {

        return (

            <div
                style={{
                    marginTop: "30px",
                    padding: "40px",
                    background: "#1e293b",
                    borderRadius: "15px",
                    border: "1px solid #334155",
                }}
            >

                <h2>🤖 Investigation Workspace</h2>

                <p
                    style={{
                        color: "#94a3b8",
                        marginTop: "20px",
                    }}
                >
                    Select an incident from the table to begin the investigation.
                </p>

            </div>

        );

    }

    if (loading) {

        return (

            <div
                style={{
                    marginTop: "30px",
                    padding: "40px",
                    background: "#1e293b",
                    borderRadius: "15px",
                    border: "1px solid #334155",
                }}
            >

                <h2>🤖 SOCPilot AI</h2>

                <p
                    style={{
                        color: "#38bdf8",
                        marginTop: "20px",
                    }}
                >
                    🔍 Analysing incident...
                </p>

            </div>

        );

    }

    if (!investigation) {

        return (

            <div
                style={{
                    marginTop: "30px",
                    padding: "40px",
                    background: "#1e293b",
                    borderRadius: "15px",
                    border: "1px solid #334155",
                }}
            >

                <h2>Investigation</h2>

                <p
                    style={{
                        color: "#ef4444",
                        marginTop: "20px",
                    }}
                >
                    Unable to load investigation.
                </p>

            </div>

        );

    }

    return (

        <div
            style={{
                display: "grid",
                gridTemplateColumns: "2.2fr 1fr",
                gap: "30px",
                marginTop: "30px",
                alignItems: "start",
            }}
        >

            {/* LEFT COLUMN */}

            <div
                style={{
                    display: "flex",
                    flexDirection: "column",
                    gap: "25px",
                }}
            >

                <IncidentOverviewCard
                    incident={incident}
            />
                <InvestigationCard
                    investigation={investigation}
                />

                <AIChatCard
                    incidentId={incident.incident_id}
                />

                <TimelineCard
                    incidentId={incident.incident_id}
                />

                <AutomationCard
                    incidentId={incident.incident_id}
                />

                <NotesCard
                    incidentId={incident.incident_id}
                />

            </div>

            {/* RIGHT COLUMN */}

            <div
                style={{
                    display: "flex",
                    flexDirection: "column",
                    gap: "25px",
                    position: "sticky",
                    top: "20px",
                }}
            >

                {intel && (
                    <ThreatIntelCard intel={intel} />
                )}

                {evidence && (
                    <EvidenceCard evidence={evidence} />
                )}

                <div
                    style={{
                        background: "#1e293b",
                        borderRadius: "15px",
                        border: "1px solid #334155",
                        padding: "25px",
                    }}
                >

                    <h2
                        style={{
                            marginTop: 0,
                        }}
                    >
                        📊 Investigation Summary
                    </h2>

                    <div
                        style={{
                            display: "flex",
                            flexDirection: "column",
                            gap: "16px",
                            marginTop: "20px",
                            color: "#cbd5e1",
                        }}
                    >

                        <div>
                            🚨 Severity
                            <strong style={{ float: "right" }}>
                                {incident.severity}
                            </strong>
                        </div>

                        <div>
                            📌 Status
                            <strong style={{ float: "right" }}>
                                {incident.status}
                            </strong>
                        </div>

                        <div>
                            🌍 Source IP
                            <strong style={{ float: "right" }}>
                                {incident.source_ip}
                            </strong>
                        </div>

                        <div>
                            🎯 MITRE
                            <strong style={{ float: "right" }}>
                                {incident.mitre_technique}
                            </strong>
                        </div>

                        <div>
                            🚨 Alerts
                            <strong style={{ float: "right" }}>
                                {incident.alerts}
                            </strong>
                        </div>

                    </div>

                </div>

            </div>

        </div>

    );

}

export default IncidentDetails;