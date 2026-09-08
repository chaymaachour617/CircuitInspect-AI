import "./TopDefectsCard.css";
import { ArrowRight } from "lucide-react";

const defects = [
  {
    name: "Missing Component",
    value: 42,
    color: "#06B6D4",
  },
  {
    name: "Misalignment",
    value: 31,
    color: "#06B6D4",
  },
  {
    name: "Cold Solder Joint",
    value: 24,
    color: "#06B6D4",
  },
  {
    name: "Wrong Component",
    value: 14,
    color: "#06B6D4",
  },
  {
    name: "Others",
    value: 12,
    color: "#94A3B8",
  },
];

export default function TopDefectsCard() {
  return (
    <div className="top-defects-card">

      <div className="top-defects-header">

        <div>
          <h3>Défauts les plus fréquents</h3>
          <p>Détections confirmées • ce mois</p>
        </div>

        <button className="report-button">
          Voir le rapport
          <ArrowRight size={18} />
        </button>

      </div>

      <div className="defects-list">

        {defects.map((defect) => (

          <div
            key={defect.name}
            className="defect-item"
          >

            <div className="defect-label">
              {defect.name}
            </div>

            <div className="progress-container">

              <div className="progress-bg">

                <div
                  className="progress-fill"
                  style={{
                    width: `${defect.value * 2.2}%`,
                    background: defect.color,
                  }}
                />

              </div>

              <span>{defect.value}</span>

            </div>

          </div>

        ))}

      </div>

    </div>
  );
}