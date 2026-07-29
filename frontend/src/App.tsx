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

                    path="/investigation"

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

            </Routes>

        </Layout>

    );

}

export default App;