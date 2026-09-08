import "./Hero.css";
import { useNavigate } from "react-router-dom";

export default function Hero() {
  const navigate = useNavigate();

  return (
    <div className="hero">
      <div>
        <p className="breadcrumb">Workspace / Tableau de bord</p>

        <span className="hero-date">MARDI 18 JUIN 2024 · ÉQUIPE QUALITÉ</span>

        <h1>
          Bonjour Louise,
          <span> bienvenue sur CircuitInspect AI</span>
        </h1>

        <p className="hero-description">
          Voici la synthèse de votre production et des inspections récentes.
        </p>
      </div>

      <button className="inspection-button" onClick={() => navigate("/inspection")}>
        + Lancer une inspection
      </button>
    </div>
  );
}