import { useEffect, useState } from "react";

import api from "./services/api";
import useWebSocket from "./hooks/useWebSocket";

import type { DashboardData } from "./types/dashboard";
import type { Incident } from "./types/incident";
import type { LiveEvent } from "./types/liveEvent";

import LiveFeed from "./components/LiveFeed";
import Layout from "./components/Layout";
import Dashboard from "./components/Dashboard";
import IncidentTable from "./components/IncidentTable";
import IncidentDetails from "./components/IncidentDetails";

function App() {
    const [dashboard, setDashboard] = useState<DashboardData | null>(null);

    const [incidents, setIncidents] = useState<Incident[]>([]);

    const [selectedIncident, setSelectedIncident] =
        useState<Incident | null>(null);

    const [loading, setLoading] = useState(true);

    const [lastUpdated, setLastUpdated] =
        useState(new Date());
    const [events, setEvents] = useState<LiveEvent[]>([]);
    const loadData = async () => {
        try {
            const [dashboardResponse, incidentsResponse] =
                await Promise.all([
                    api.get<DashboardData>("/dashboard/"),
                    api.get<Incident[]>("/incidents/"),
                ]);

            setDashboard(dashboardResponse.data);

            setIncidents(incidentsResponse.data);

            setLastUpdated(new Date());

            // Automatically select the first incident
            if (
                incidentsResponse.data.length > 0 &&
                selectedIncident === null
            ) {
                setSelectedIncident(
                    incidentsResponse.data[0]
                );
            }
        } catch (error) {
            console.error(error);
        } finally {
            setLoading(false);
        }
    };

   useWebSocket({
    onMessage: (message) => {
        console.log(message);

        const event: LiveEvent = {
            id: Date.now(),

            type: message.type,

            message:
                message.message ??
                "New activity detected",

            time: new Date().toLocaleTimeString(),
        };

        setEvents((previous) => [
            event,
            ...previous,
        ]);

        if (
            message.type ===
            "dashboard_update"
        ) {
            loadData();
        }
    },
});

    useEffect(() => {
        loadData();

        const interval = setInterval(() => {
            loadData();
        }, 5000);

        return () => clearInterval(interval);
    }, []);

    if (loading) {
        return (
            <div
                style={{
                    height: "100vh",
                    display: "flex",
                    justifyContent: "center",
                    alignItems: "center",
                    background: "#0f172a",
                    color: "white",
                    fontSize: "30px",
                    fontWeight: "bold",
                }}
            >
                🛡 Loading SOCPilot...
            </div>
        );
    }

    if (!dashboard) {
        return (
            <div
                style={{
                    color: "white",
                    background: "#0f172a",
                    height: "100vh",
                    display: "flex",
                    justifyContent: "center",
                    alignItems: "center",
                }}
            >
                Failed to load dashboard.
            </div>
        );
    }

    return (
        <Layout
            lastUpdated={lastUpdated}
            onRefresh={loadData}
        >
            <Dashboard data={dashboard} />

            <IncidentTable
                incidents={incidents}
                onSelect={setSelectedIncident}
                selectedIncident={selectedIncident}
            />

            <IncidentDetails
                incident={selectedIncident}
            />

            <LiveFeed events={events} />
        </Layout>
    );
}

export default App;