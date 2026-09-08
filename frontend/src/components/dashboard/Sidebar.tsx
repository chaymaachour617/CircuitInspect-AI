import { useNavigate, useLocation } from "react-router-dom";
import {
  LayoutDashboard,
  Plus,
  ClipboardList,
  Boxes,
  Crosshair,
  BookOpen,
  BarChart3,
  Settings as SettingsIcon,
  Cpu,
} from "lucide-react";

import "./Dashboard.css";

export default function Sidebar() {
  const navigate = useNavigate();
  const location = useLocation();

  const navItems = [
    { path: "/dashboard", icon: LayoutDashboard, label: "Tableau de bord" },
    { path: "/inspection", icon: Plus, label: "Nouvelle inspection" },
    { path: "/history", icon: ClipboardList, label: "Historique" },
    { path: "/pcb", icon: Boxes, label: "Gestion PCB" },
    { path: "/geometry", icon: Crosshair, label: "Analyse Géométrique" },
    { path: "/documentation", icon: BookOpen, label: "Documentation" },
    { path: "/reports", icon: BarChart3, label: "Rapports" },
    { path: "/settings", icon: SettingsIcon, label: "Paramètres" },
  ];

  return (
    <aside className="sidebar">
      <div>
        <div className="sidebar-logo" onClick={() => navigate("/dashboard")} style={{ cursor: "pointer" }}>
          <Cpu size={28} />
        </div>

        <nav>
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = location.pathname === item.path;
            return (
              <a
                key={item.path}
                className={isActive ? "active" : ""}
                onClick={() => navigate(item.path)}
                title={item.label}
              >
                <Icon size={22} />
              </a>
            );
          })}
        </nav>
      </div>

      <div className="sidebar-user" onClick={() => navigate("/")} title="Déconnexion" style={{ cursor: "pointer" }}>
        LM
      </div>
    </aside>
  );
}