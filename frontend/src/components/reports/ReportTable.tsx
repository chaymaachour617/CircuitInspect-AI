import "./ReportTable.css";
import { Eye, Download, Trash2 } from "lucide-react";
import type { ReportRecord } from "../../types";

interface Props {
  reports: ReportRecord[];
  selectedId?: string;
  onSelect: (report: ReportRecord) => void;
  onDownload: (report: ReportRecord) => void;
  onDelete: (id: string) => void;
  loading?: boolean;
}

export default function ReportTable({
  reports,
  selectedId,
  onSelect,
  onDownload,
  onDelete,
  loading,
}: Props) {
  if (loading) {
    return (
      <div className="report-table" style={{ padding: "40px", textAlign: "center", color: "#64748B" }}>
        Chargement des rapports...
      </div>
    );
  }

  if (reports.length === 0) {
    return (
      <div className="report-table" style={{ padding: "40px", textAlign: "center", color: "#64748B" }}>
        Aucun rapport disponible.
      </div>
    );
  }

  return (
    <div className="report-table">
      <table>
        <thead>
          <tr>
            <th>Rapport</th>
            <th>PCB</th>
            <th>Date</th>
            <th>Statut</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {reports.map((r) => (
            <tr
              key={r.id}
              style={{
                background: selectedId === r.id ? "#F1F5F9" : "transparent",
              }}
            >
              <td>
                <strong>{r.id}</strong>
              </td>
              <td>{r.pcb}</td>
              <td>{r.date}</td>
              <td>
                <span
                  style={{
                    padding: "4px 10px",
                    borderRadius: "6px",
                    background: "#F0FDF4",
                    color: "#166534",
                    fontWeight: 600,
                    fontSize: "12px",
                  }}
                >
                  {r.status}
                </span>
              </td>
              <td>
                <div style={{ display: "flex", gap: "8px" }}>
                  <button
                    onClick={() => onSelect(r)}
                    style={{
                      background: "none",
                      border: "none",
                      color: "#2563EB",
                      cursor: "pointer",
                      padding: "4px",
                    }}
                    title="Sélectionner"
                  >
                    <Eye size={18} />
                  </button>

                  <button
                    onClick={() => onDownload(r)}
                    style={{
                      background: "none",
                      border: "none",
                      color: "#10B981",
                      cursor: "pointer",
                      padding: "4px",
                    }}
                    title="Télécharger"
                  >
                    <Download size={18} />
                  </button>

                  <button
                    onClick={() => {
                      if (window.confirm(`Supprimer le rapport ${r.id} ?`)) {
                        onDelete(r.id);
                      }
                    }}
                    style={{
                      background: "none",
                      border: "none",
                      color: "#EF4444",
                      cursor: "pointer",
                      padding: "4px",
                    }}
                    title="Supprimer"
                  >
                    <Trash2 size={18} />
                  </button>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}