import { AlertTriangle, Brain } from "lucide-react";
import "./AlertCards.css";

export default function AlertCards() {
  return (
    <div className="alerts-grid">

      <div className="alert-card critical">

        <AlertTriangle size={32} />

        <div>

          <h3>3 défauts critiques détectés</h3>

          <p>
            Principalement sur PCB-PWR-018 • Ligne 04
          </p>

        </div>

      </div>

      <div className="alert-card info">

        <Brain size={32} />

        <div>

          <h3>Modèle IA mis à jour</h3>

          <p>
            Version 2.4.1 active depuis 08:30
          </p>

        </div>

      </div>

    </div>
  );
}