import Sidebar from "../components/dashboard/Sidebar";
import Header from "../components/dashboard/Header";
import { Outlet } from "react-router-dom";

export default function WorkspaceLayout() {
  return (
    <div className="dashboard">
      <Sidebar />
      <main className="dashboard-content">
        <Header />
        <Outlet />
      </main>
    </div>
  );
}
