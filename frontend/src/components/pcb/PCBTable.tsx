import "./PCBTable.css";
import { Eye, Pencil, Trash2 } from "lucide-react";
import type { PCB } from "../../types";

interface Props {
  pcbs: PCB[];
  onView?: (pcb: PCB) => void;
  onEdit?: (pcb: PCB) => void;
  onDelete?: (id: number) => void;
  loading?: boolean;
}

export default function PCBTable({ pcbs, onView, onEdit, onDelete, loading }: Props) {
  if (loading) {
    return (
      <div className="pcb-table-card" style={{ padding: "40px", textAlign: "center", color: "#64748B" }}>
        Chargement des cartes PCB...
      </div>
    );
  }

  if (pcbs.length === 0) {
    return (
      <div className="pcb-table-card" style={{ padding: "40px", textAlign: "center", color: "#64748B" }}>
        Aucune carte PCB trouvée.
      </div>
    );
  }

  return (
    <div className="pcb-table-card">
      <table className="pcb-table">
        <thead>
          <tr>
            <th>Code</th>
            <th>Model</th>
            <th>Version</th>
            <th>Manufacturer</th>
            <th>Status</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {pcbs.map((pcb) => (
            <tr key={pcb.id}>
              <td>
                <strong>{pcb.pcb_code}</strong>
              </td>
              <td>{pcb.model}</td>
              <td>{pcb.version}</td>
              <td>{pcb.manufacturer}</td>
              <td>
                <span
                  className={
                    pcb.status === "ACTIVE" ? "status active" : "status inactive"
                  }
                >
                  {pcb.status}
                </span>
              </td>
              <td>
                {onView && (
                  <button
                    className="icon-btn view"
                    title="Voir détails"
                    onClick={() => onView(pcb)}
                  >
                    <Eye size={18} />
                  </button>
                )}
                {onEdit && (
                  <button
                    className="icon-btn edit"
                    title="Modifier"
                    onClick={() => onEdit(pcb)}
                  >
                    <Pencil size={18} />
                  </button>
                )}
                {onDelete && (
                  <button
                    className="icon-btn delete"
                    title="Supprimer"
                    onClick={() => {
                      if (window.confirm(`Voulez-vous supprimer la carte ${pcb.pcb_code} ?`)) {
                        onDelete(pcb.id);
                      }
                    }}
                  >
                    <Trash2 size={18} />
                  </button>
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}