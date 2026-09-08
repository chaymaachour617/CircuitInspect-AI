import "./InspectionPage.css";
import "./InspectionWizard.css";
import "../../components/inspection/Stepper/Stepper.css";
import UploadCard from "../../components/inspection/UploadCard/UploadCard";
import GeometryComparison from "../../components/inspection/GeometryComparison/GeometryComparison";
import GeometryAnalysis from "../../components/inspection/GeometryAnalysis/GeometryAnalysis";
import AIInspection from "../../components/inspection/AIInspection/AIInspection";
import ResultCard from "../../components/inspection/ResultCard/ResultCard";
import ProgressCard from "../../components/inspection/ProgressCard/ProgressCard";
import ReportCard from "../../components/inspection/ReportCard/ReportCard";
import { useInspection } from "../../hooks/useInspection";
import { useInspectionContext } from "../../context/InspectionContext";
import { Loader2, Play, ChevronRight, ChevronLeft, CheckCircle2 } from "lucide-react";
import { useState } from "react";

const STEPS = [
  { label: "Identification" },
  { label: "Import" },
  { label: "Alignement" },
  { label: "Inspection IA" },
  { label: "Validation" },
  { label: "Rapport" },
];

export default function InspectionPage() {
  const { runInspectionEngine, loading } = useInspection();
  const { pcbImageFile, goldenImageFile, currentInspection } = useInspectionContext();
  const [currentStep, setCurrentStep] = useState(0);
  const [userMsg, setUserMsg] = useState<string | null>(null);

  const goNext = () => setCurrentStep((s) => Math.min(s + 1, STEPS.length - 1));
  const goPrev = () => setCurrentStep((s) => Math.max(s - 1, 0));

  const handleStartInspection = async () => {
    setUserMsg(null);
    let targetFile = pcbImageFile;

    if (!targetFile) {
      const canvas = document.createElement("canvas");
      canvas.width = 640;
      canvas.height = 480;
      const ctx = canvas.getContext("2d");
      if (ctx) {
        ctx.fillStyle = "#064e3b";
        ctx.fillRect(0, 0, 640, 480);
        ctx.fillStyle = "#f59e0b";
        ctx.fillRect(100, 100, 150, 100);
        ctx.fillStyle = "#ffffff";
        ctx.fillText("CIRCUITINSPECT SAMPLE PCB", 120, 150);
      }
      const blob = await new Promise<Blob>((resolve) => canvas.toBlob((b) => resolve(b!), "image/png"));
      targetFile = new File([blob], "sample_pcb.png", { type: "image/png" });
    }

    try {
      await runInspectionEngine(targetFile, goldenImageFile);
      setUserMsg("Inspection terminée avec succès !");
      // Auto-advance to Inspection IA step
      setCurrentStep(3);
    } catch (err: any) {
      setUserMsg(`Erreur lors de l'inspection: ${err.message}`);
    }
  };

  const renderStepContent = () => {
    switch (currentStep) {
      // Step 1 — Identification
      case 0:
        return (
          <div className="wizard-step-content">
            <div className="wizard-info-box">
              <CheckCircle2 size={22} color="#2563EB" />
              <div>
                <h3>Étape 1 – Identification</h3>
                <p>Identifiez la carte PCB à inspecter. Sélectionnez le modèle correspondant et vérifiez les paramètres d'inspection avant de continuer.</p>
              </div>
            </div>
            <div className="wizard-fields">
              <div className="wizard-field">
                <label>Référence de la carte</label>
                <input type="text" placeholder="Ex: STM32-CTRL-v2.3" />
              </div>
              <div className="wizard-field">
                <label>Ligne de production</label>
                <input type="text" placeholder="Ex: Ligne A – Poste 4" />
              </div>
              <div className="wizard-field">
                <label>Opérateur</label>
                <input type="text" placeholder="Nom de l'opérateur" />
              </div>
              <div className="wizard-field">
                <label>Priorité</label>
                <select>
                  <option value="normal">Normale</option>
                  <option value="urgent">Urgente</option>
                  <option value="routine">Routine</option>
                </select>
              </div>
            </div>
          </div>
        );

      // Step 2 — Import
      case 1:
        return (
          <div className="wizard-step-content">
            <UploadCard />
          </div>
        );

      // Step 3 — Alignement
      case 2:
        return (
          <div className="wizard-step-content">
            <div className="wizard-info-box">
              <CheckCircle2 size={22} color="#2563EB" />
              <div>
                <h3>Étape 3 – Alignement Géométrique</h3>
                <p>Lancez l'inspection pour aligner la carte PCB avec le Golden Board de référence via ORB + Homographie.</p>
              </div>
            </div>
            <div className="geometry-grid">
              <GeometryComparison />
              <GeometryAnalysis />
            </div>
          </div>
        );

      // Step 4 — Inspection IA
      case 3:
        return (
          <div className="wizard-step-content">
            {userMsg && (
              <div className="wizard-info-box" style={{ background: currentInspection ? "#F0FDF4" : "#FEF9C3", borderColor: currentInspection ? "#86EFAC" : "#FDE047" }}>
                <CheckCircle2 size={22} color={currentInspection ? "#16A34A" : "#CA8A04"} />
                <div>
                  <p style={{ color: currentInspection ? "#166534" : "#854D0E", fontWeight: 500 }}>{userMsg}</p>
                </div>
              </div>
            )}
            <AIInspection />
          </div>
        );

      // Step 5 — Validation
      case 4:
        return (
          <div className="wizard-step-content">
            <ResultCard />
            <ProgressCard />
          </div>
        );

      // Step 6 — Rapport
      case 5:
        return (
          <div className="wizard-step-content">
            <ReportCard />
          </div>
        );

      default:
        return null;
    }
  };

  return (
    <div className="inspection-page">
      {/* Header */}
      <div className="inspection-header">
        <div>
          <h1>Nouvelle inspection</h1>
          <p>Lancez une nouvelle analyse IA sur une carte électronique.</p>
        </div>

        <button
          className="start-btn"
          onClick={handleStartInspection}
          disabled={loading}
          style={{ display: "flex", alignItems: "center", gap: "8px", cursor: loading ? "not-allowed" : "pointer" }}
        >
          {loading ? (
            <>
              <Loader2 size={18} style={{ animation: "spin 1s linear infinite" }} />
              Analyse en cours...
            </>
          ) : (
            <>
              <Play size={18} />
              Commencer l'inspection
            </>
          )}
        </button>
      </div>

      {/* Stepper */}
      <div className="stepper">
        {STEPS.map((step, index) => {
          const isDone = index < currentStep;
          const isActive = index === currentStep;
          return (
            <div
              key={step.label}
              className="step"
              onClick={() => setCurrentStep(index)}
              style={{ cursor: "pointer" }}
            >
              <div className={`circle ${isActive ? "active" : isDone ? "done" : ""}`}>
                {isDone ? <CheckCircle2 size={20} color="white" /> : index + 1}
              </div>
              <span style={{ color: isActive ? "#2563EB" : isDone ? "#16A34A" : "#64748b", fontWeight: isActive || isDone ? 700 : 600 }}>
                {step.label}
              </span>
            </div>
          );
        })}
      </div>

      {/* Step Content */}
      {renderStepContent()}

      {/* Navigation Buttons */}
      <div className="wizard-nav">
        <button
          className="wizard-btn-prev"
          onClick={goPrev}
          disabled={currentStep === 0}
        >
          <ChevronLeft size={18} />
          Précédent
        </button>

        {currentStep < STEPS.length - 1 ? (
          <button className="wizard-btn-next" onClick={goNext}>
            Suivant
            <ChevronRight size={18} />
          </button>
        ) : (
          <button className="wizard-btn-next" style={{ background: "#16A34A" }} onClick={() => setCurrentStep(0)}>
            <CheckCircle2 size={18} />
            Terminer
          </button>
        )}
      </div>
    </div>
  );
}