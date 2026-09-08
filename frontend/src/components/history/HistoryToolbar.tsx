import "./HistoryToolbar.css";
import { Search, Filter, Download } from "lucide-react";

interface Props {
  searchTerm: string;
  onSearchChange: (val: string) => void;
  statusFilter: string;
  onFilterChange: (status: string) => void;
  onExport: () => void;
}

export default function HistoryToolbar({
  searchTerm,
  onSearchChange,
  statusFilter,
  onFilterChange,
  onExport,
}: Props) {
  return (
    <div className="history-toolbar">
      <div className="history-search">
        <Search size={18} />
        <input
          placeholder="Rechercher une inspection (ID, PCB, Défaut)..."
          value={searchTerm}
          onChange={(e) => onSearchChange(e.target.value)}
        />
      </div>

      <div className="toolbar-actions" style={{ display: "flex", gap: "10px", alignItems: "center" }}>
        <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
          <Filter size={18} style={{ color: "#64748B" }} />
          <select
            value={statusFilter}
            onChange={(e) => onFilterChange(e.target.value)}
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
            <option value="PASSED">PASSED</option>
            <option value="FAILED">FAILED</option>
          </select>
        </div>

        <button className="export" onClick={onExport} style={{ cursor: "pointer" }}>
          <Download size={18} />
          Exporter CSV
        </button>
      </div>
    </div>
  );
}