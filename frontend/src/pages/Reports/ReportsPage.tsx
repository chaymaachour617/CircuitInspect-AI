import "./ReportsPage.css";
import ReportCard from "../../components/reports/ReportCard";
import ReportTable from "../../components/reports/ReportTable";
import { useReports } from "../../hooks/useReports";
import { useState } from "react";
import { X, FileText, Download } from "lucide-react";

export default function ReportsPage() {
  const {
    reports,
    loading,
    selectedReport,
    setSelectedReport,
    downloadReport,
    removeReport,
  } = useReports();

  const [isPreviewOpen, setIsPreviewOpen] = useState(false);

  return (
    <div className="reports-page">
      <div className="page-header">
        <span className="breadcrumb">Workspace / Rapports</span>
        <h1>Rapports d'inspection ({reports.length})</h1>
        <p>Consultez et téléchargez les rapports PDF / TXT générés par le système.</p>
      </div>

      <ReportCard
        report={selectedReport}
        onPreview={() => setIsPreviewOpen(true)}
        onDownload={() => selectedReport && downloadReport(selectedReport)}
      />

      <ReportTable
        reports={reports}
        selectedId={selectedReport?.id}
        onSelect={(r) => setSelectedReport(r)}
        onDownload={(r) => downloadReport(r)}
        onDelete={(id) => removeReport(id)}
        loading={loading}
      />

      {/* Preview Modal */}
      {isPreviewOpen && selectedReport && (
        <div className="modal-overlay">
          <div className="pcb-modal" style={{ maxWidth: "600px" }}>
            <div className="modal-header">
              <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
                <FileText size={24} color="#2563EB" />
                <h2>Aperçu du Rapport - {selectedReport.id}</h2>
              </div>
              <button onClick={() => setIsPreviewOpen(false)} type="button">
                <X size={22} />
              </button>
            </div>

            <div style={{ padding: "20px 24px", background: "#F8FAFC", borderRadius: "12px", margin: "16px 24px" }}>
              <div style={{ display: "flex", justifyContent: "space-between", marginBottom: "12px" }}>
                <span style={{ color: "#64748B", fontSize: "14px" }}>Carte PCB</span>
                <strong style={{ color: "#0F172A" }}>{selectedReport.pcb}</strong>
              </div>

              <div style={{ display: "flex", justifyContent: "space-between", marginBottom: "12px" }}>
                <span style={{ color: "#64748B", fontSize: "14px" }}>Date d'inspection</span>
                <strong style={{ color: "#0F172A" }}>{selectedReport.date}</strong>
              </div>

              <div style={{ display: "flex", justifyContent: "space-between", marginBottom: "16px" }}>
                <span style={{ color: "#64748B", fontSize: "14px" }}>Statut</span>
                <span style={{ padding: "2px 8px", background: "#F0FDF4", color: "#166534", borderRadius: "6px", fontWeight: 600, fontSize: "12px" }}>
                  {selectedReport.status}
                </span>
              </div>

              <hr style={{ border: "none", borderTop: "1px solid #E2E8F0", margin: "12px 0" }} />

              <h4 style={{ margin: "0 0 8px 0", color: "#334155" }}>Résumé de l'inspection</h4>
              <p style={{ color: "#475569", lineHeight: 1.6, fontSize: "14px" }}>
                {selectedReport.summary || "Rapport d'inspection valide généré par CircuitInspect AI."}
              </p>
            </div>

            <div className="modal-footer">
              <button className="cancel-btn" onClick={() => setIsPreviewOpen(false)}>
                Fermer
              </button>
              <button
                className="save-btn"
                onClick={() => {
                  downloadReport(selectedReport);
                  setIsPreviewOpen(false);
                }}
              >
                <Download size={18} />
                Télécharger
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}