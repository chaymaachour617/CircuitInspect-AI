import "./HistoryTable.css";
import type { InspectionHistoryRecord } from "../../types";

interface Props {
  inspections: InspectionHistoryRecord[];
  loading?: boolean;
  currentPage: number;
  totalPages: number;
  onPageChange: (page: number) => void;
}

export default function HistoryTable({
  inspections,
  loading,
  currentPage,
  totalPages,
  onPageChange,
}: Props) {
  if (loading) {
    return (
      <div className="history-table" style={{ padding: "40px", textAlign: "center", color: "#64748B" }}>
        Chargement de l'historique...
      </div>
    );
  }

  if (inspections.length === 0) {
    return (
      <div className="history-table" style={{ padding: "40px", textAlign: "center", color: "#64748B" }}>
        Aucune inspection trouvée.
      </div>
    );
  }

  return (
    <div className="history-table">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>PCB</th>
            <th>Date</th>
            <th>Défaut</th>
            <th>Confiance</th>
            <th>Statut</th>
          </tr>
        </thead>
        <tbody>
          {inspections.map((i) => (
            <tr key={i.id}>
              <td>
                <strong>{i.id}</strong>
              </td>
              <td>{i.pcb}</td>
              <td>{i.date}</td>
              <td>{i.defect}</td>
              <td>{i.confidence}</td>
              <td>
                <span className={i.status === "PASSED" ? "passed" : "failed"}>
                  {i.status}
                </span>
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      {/* Pagination Controls */}
      <div
        style={{
          display: "flex",
          justify: "space-between",
          alignItems: "center",
          padding: "16px 20px",
          borderTop: "1px solid #E2E8F0",
          background: "#F8FAFC",
        }}
      >
        <span style={{ fontSize: "14px", color: "#64748B" }}>
          Page {currentPage} sur {totalPages}
        </span>

        <div style={{ display: "flex", gap: "8px" }}>
          <button
            onClick={() => onPageChange(currentPage - 1)}
            disabled={currentPage <= 1}
            style={{
              padding: "6px 14px",
              borderRadius: "6px",
              border: "1px solid #CBD5E1",
              background: currentPage <= 1 ? "#F1F5F9" : "white",
              cursor: currentPage <= 1 ? "not-allowed" : "pointer",
              fontSize: "13px",
              fontWeight: 600,
            }}
          >
            Précédent
          </button>

          <button
            onClick={() => onPageChange(currentPage + 1)}
            disabled={currentPage >= totalPages}
            style={{
              padding: "6px 14px",
              borderRadius: "6px",
              border: "1px solid #CBD5E1",
              background: currentPage >= totalPages ? "#F1F5F9" : "white",
              cursor: currentPage >= totalPages ? "not-allowed" : "pointer",
              fontSize: "13px",
              fontWeight: 600,
            }}
          >
            Suivant
          </button>
        </div>
      </div>
    </div>
  );
}