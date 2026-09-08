import "./ResultCard.css";
import { CheckCircle2, Clock3, ShieldCheck, Bug, XCircle } from "lucide-react";
import { useInspectionContext } from "../../../context/InspectionContext";

export default function ResultCard() {
  const { currentInspection } = useInspectionContext();

  const processingTime = currentInspection?.processing_time
    ? `${currentInspection.processing_time.toFixed(2)} sec`
    : "--";

  const defectCount = currentInspection?.defects ? currentInspection.defects.length : 0;
  const isPassed = currentInspection ? currentInspection.status === "PASSED" : true;
  const confidence = currentInspection ? "98.7%" : "--";

  return (
    <div className="result-card">
      <h2>Résultat de l'inspection</h2>

      <div className="result-grid">
        <div>
          <Clock3 size={22} color="#2563EB" />
          <span>Temps</span>
          <strong>{processingTime}</strong>
        </div>

        <div>
          <Bug size={22} color={defectCount > 0 ? "#DC2626" : "#16A34A"} />
          <span>Défauts</span>
          <strong>{defectCount}</strong>
        </div>

        <div>
          <ShieldCheck size={22} color="#2563EB" />
          <span>Confiance</span>
          <strong>{confidence}</strong>
        </div>

        <div>
          {isPassed ? (
            <CheckCircle2 size={22} color="#16A34A" />
          ) : (
            <XCircle size={22} color="#DC2626" />
          )}
          <span>Statut</span>
          <strong className={isPassed ? "passed" : "failed"} style={{ color: isPassed ? "#16A34A" : "#DC2626" }}>
            {currentInspection ? currentInspection.status : "EN ATTENTE"}
          </strong>
        </div>
      </div>
    </div>
  );
}