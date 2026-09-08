import "./PCBToolbar.css";
import { Search, Plus, Filter } from "lucide-react";

interface Props {
  onAdd: () => void;
  searchTerm?: string;
  onSearchChange?: (val: string) => void;
  statusFilter?: string;
  onFilterChange?: (status: string) => void;
}

export default function PCBToolbar({
  onAdd,
  searchTerm = "",
  onSearchChange,
  statusFilter = "ALL",
  onFilterChange,
}: Props) {
  return (
    <div className="pcb-toolbar">
      <div className="search">
        <Search size={18} />
        <input
          type="text"
          placeholder="Rechercher un PCB..."
          value={searchTerm}
          onChange={(e) => onSearchChange && onSearchChange(e.target.value)}
        />
      </div>

      <div className="toolbar-actions">
        <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
          <Filter size={18} style={{ color: "#64748B" }} />
          <select
            value={statusFilter}
            onChange={(e) => onFilterChange && onFilterChange(e.target.value)}
            style={{
              padding: "8px 12px",
              borderRadius: "8px",
              border: "1px solid #CBD5E1",
              background: "white",
              fontSize: "14px",
              fontWeight: 500,
              cursor: "pointer",
            }}
          >
            <option value="ALL">Tous les statuts</option>
            <option value="ACTIVE">ACTIVE</option>
            <option value="INACTIVE">INACTIVE</option>
          </select>
        </div>

        <button className="add-btn" onClick={onAdd}>
          <Plus size={18} />
          Nouveau PCB
        </button>
      </div>
    </div>
  );
}