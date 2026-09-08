import { BrowserRouter, Routes, Route } from "react-router-dom";

import LoginPage from "../pages/Login/LoginPage";
import DashboardPage from "../pages/Dashboard/DashboardPage";
import InspectionPage from "../pages/Inspection/InspectionPage";
import HistoryPage from "../pages/History/HistoryPage";
import PCBPage from "../pages/PCB/PCBPage";
import ReportsPage from "../pages/Reports/ReportsPage";
import GeometryPage from "../pages/Geometry/GeometryPage";
import DocumentationPage from "../pages/Documentation/DocumentationPage";
import SettingsPage from "../pages/Settings/SettingsPage";
import WorkspaceLayout from "./WorkspaceLayout";

export default function AppRouter() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<LoginPage />} />

        {/* Workspace layout providing persistent Sidebar and Header */}
        <Route element={<WorkspaceLayout />}>
          <Route path="/dashboard" element={<DashboardPage />} />
          <Route path="/inspection" element={<InspectionPage />} />
          <Route path="/history" element={<HistoryPage />} />
          <Route path="/pcb" element={<PCBPage />} />
          <Route path="/reports" element={<ReportsPage />} />
          <Route path="/geometry" element={<GeometryPage />} />
          <Route path="/documentation" element={<DocumentationPage />} />
          <Route path="/settings" element={<SettingsPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}