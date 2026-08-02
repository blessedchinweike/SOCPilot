import { Routes, Route } from "react-router-dom";

import Layout from "./components/Layout";

import DashboardPage from "./pages/DashboardPage";

import IncidentsPage from "./pages/IncidentsPage";

import IncidentDetailsPage from "./pages/IncidentDetailsPage";

import InvestigationPage from "./pages/InvestigationPage";

import AutomationPage from "./pages/AutomationPage";

import ThreatIntelPage from "./pages/ThreatIntelPage";

import ReportsPage from "./pages/ReportsPage";

import SettingsPage from "./pages/SettingsPage";

import AttackGraphPage from "./pages/AttackGraphPage";

import CopilotPage from "./pages/CopilotPage";

function App() {

    return (

        <Layout>

            <Routes>

                <Route

                    path="/"
                    element={<DashboardPage />}

                />

                <Route

                    path="/incidents"

                    element={<IncidentsPage />}

                />

                <Route
                    path="/incident/:id"
                    element={<IncidentDetailsPage />}
                />

                <Route

                    path="/investigation/:id"

                    element={<InvestigationPage />}

                />

                <Route

                    path="/automation"

                    element={<AutomationPage />}

                />

                <Route

                    path="/threat-intel"

                    element={<ThreatIntelPage />}

                />

                <Route

                    path="/reports"

                    element={<ReportsPage />}

                />

                <Route

                    path="/settings"

                    element={<SettingsPage />}

                />

                <Route

                    path="/attack-graph"

                    element={<AttackGraphPage />}

                />

                <Route

                    path="/copilot"

                    element={<CopilotPage />}

                />

            </Routes>

        </Layout>

    );

}

export default App;