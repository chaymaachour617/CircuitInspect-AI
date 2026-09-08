import "./ReportCard.css";
import { FileText, Download, Eye } from "lucide-react";
import type { ReportRecord } from "../../types";

interface Props {
  report: ReportRecord | null;
  onPreview: () => void;
  onDownload: () => void;
}

export default function ReportCard({ report, onPreview, onDownload }: Props) {
  if (!report) {
    return (
      <div className="report-card">
        <div>
          <FileText size={45} color="#94A3B8" />
          <h2>Aucun rapport sélectionné</h2>
        </div>
      </div>
    );
  }

  return (
    <div className="report-card">
      <div>
        <FileText size={45} color="#2563EB" />
        <h2>Rapport {report.id}</h2>
        <p>Inspection {report.pcb}</p>
      </div>

      <div className="report-actions">
        <button onClick={onPreview} style={{ cursor: "pointer" }}>
          <Eye size={18} />
          Prévisualiser
        </button>

        <button className="download" onClick={onDownload} style={{ cursor: "pointer" }}>
          <Download size={18} />
          Télécharger
        </button>
      </div>
    </div>
  );
}