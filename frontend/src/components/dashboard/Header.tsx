import { Search, Bell, Moon, Sun } from "lucide-react";
import { useState } from "react";
import { useNavigate } from "react-router-dom";
import "./Header.css";

export default function Header() {
  const navigate = useNavigate();
  const [dark, setDark] = useState(false);
  const [notifications, setNotifications] = useState(false);

  return (
    <header className="header">
      <div className="search">
        <Search size={18} />
        <input
          type="text"
          placeholder="Rechercher carte PCB, rapport, inspection..."
          onKeyDown={(e) => {
            if (e.key === "Enter") {
              navigate("/history");
            }
          }}
        />
      </div>

      <div className="header-right">
        <button
          style={{ background: "none", border: "none", cursor: "pointer", position: "relative", display: "flex", alignItems: "center" }}
          onClick={() => setNotifications(!notifications)}
          title="Notifications"
        >
          <Bell size={20} color={notifications ? "#2563EB" : "#64748B"} />
        </button>

        <div className="status">
          <span className="dot"></span>
          IA opérationnelle
        </div>

        <button
          style={{ background: "none", border: "none", cursor: "pointer", display: "flex", alignItems: "center" }}
          onClick={() => setDark(!dark)}
          title="Mode Sombre / Clair"
        >
          {dark ? <Sun size={20} color="#F59E0B" /> : <Moon size={20} color="#64748B" />}
        </button>

        <div
          className="avatar"
          onClick={() => navigate("/")}
          title="Se déconnecter"
          style={{ cursor: "pointer" }}
        >
          LM
        </div>
      </div>
    </header>
  );
}