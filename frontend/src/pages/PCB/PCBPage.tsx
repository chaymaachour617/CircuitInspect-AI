import "./PCBPage.css";
import { useState } from "react";
import PCBTable from "../../components/pcb/PCBTable";
import PCBForm from "../../components/pcb/PCBForm";
import PCBToolbar from "../../components/pcb/PCBToolbar";
import { usePCBs } from "../../hooks/usePCBs";
import type { PCB, PCBInput } from "../../types";
import { X, Info } from "lucide-react";

export default function PCBPage() {
  const {
    pcbs,
    loading,
    error,
    searchTerm,
    setSearchTerm,
    statusFilter,
    setStatusFilter,
    stats,
    addPCB,
    editPCB,
    removePCB,
  } = usePCBs();

  const [isFormOpen, setIsFormOpen] = useState(false);
  const [selectedPcb, setSelectedPcb] = useState<PCB | null>(null);
  const [viewPcb, setViewPcb] = useState<PCB | null>(null);

  const handleCreateOrUpdate = async (data: PCBInput) => {
    if (selectedPcb) {
      await editPCB(selectedPcb.id, data);
    } else {
      await addPCB(data);
    }
    setSelectedPcb(null);
  };

  const handleOpenEdit = (pcb: PCB) => {
    setSelectedPcb(pcb);
    setIsFormOpen(true);
  };

  const handleCloseForm = () => {
    setIsFormOpen(false);
    setSelectedPcb(null);
  };

  return (
    <div className="pcb-page">
      {/* Header */}
      <div className="pcb-header">
        <div>
          <p className="breadcrumb">Workspace / PCB Manager</p>
          <h1>Gestion des cartes PCB</h1>
          <p className="subtitle">
            Gérez les cartes électroniques enregistrées dans CircuitInspect AI.
          </p>
        </div>
      </div>

      {/* Error banner */}
      {error && (
        <div
          style={{
            background: "#FFFBEB",
            border: "1px solid #FCD34D",
            color: "#B45309",
            padding: "12px 16px",
            borderRadius: "12px",
            fontSize: "14px",
            marginBottom: "16px",
          }}
        >
          {error}
        </div>
      )}

      {/* Toolbar */}
      <PCBToolbar
        onAdd={() => {
          setSelectedPcb(null);
          setIsFormOpen(true);
        }}
        searchTerm={searchTerm}
        onSearchChange={setSearchTerm}
        statusFilter={statusFilter}
        onFilterChange={setStatusFilter}
      />

      {/* Stats Section */}
      <div className="pcb-stats">
        <div className="pcb-stat-card">
          <span>Total PCB</span>
          <h2>{stats.total}</h2>
          <p>Cartes enregistrées</p>
        </div>

        <div className="pcb-stat-card">
          <span>Actifs</span>
          <h2>{stats.active}</h2>
          <p>{stats.activePercentage}% en production</p>
        </div>

        <div className="pcb-stat-card">
          <span>Inactifs</span>
          <h2>{stats.inactive}</h2>
          <p>{100 - stats.activePercentage}% inactifs</p>
        </div>

        <div className="pcb-stat-card">
          <span>Fabricants</span>
          <h2>{stats.manufacturersCount}</h2>
          <p>Différents fournisseurs</p>
        </div>
      </div>

      {/* Table */}
      <PCBTable
        pcbs={pcbs}
        loading={loading}
        onView={(pcb) => setViewPcb(pcb)}
        onEdit={(pcb) => handleOpenEdit(pcb)}
        onDelete={(id) => removePCB(id)}
      />

      {/* Form Modal */}
      {isFormOpen && (
        <PCBForm
          onClose={handleCloseForm}
          onSubmit={handleCreateOrUpdate}
          initialData={selectedPcb}
        />
      )}

      {/* View Details Modal */}
      {viewPcb && (
        <div className="modal-overlay">
          <div className="pcb-modal" style={{ maxWidth: "500px" }}>
            <div className="modal-header">
              <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
                <Info size={22} color="#2563EB" />
                <h2>Détails carte PCB</h2>
              </div>
              <button onClick={() => setViewPcb(null)} type="button">
                <X size={22} />
              </button>
            </div>

            <div style={{ padding: "20px 24px", display: "flex", flexDirection: "column", gap: "14px" }}>
              <div>
                <small style={{ color: "#64748B" }}>Code PCB</small>
                <h3 style={{ margin: "2px 0 0 0", color: "#0F172A" }}>{viewPcb.pcb_code}</h3>
              </div>

              <div style={{ display: "flex", gap: "20px" }}>
                <div style={{ flex: 1 }}>
                  <small style={{ color: "#64748B" }}>Modèle</small>
                  <p style={{ margin: "2px 0 0 0", fontWeight: 600 }}>{viewPcb.model}</p>
                </div>
                <div style={{ flex: 1 }}>
                  <small style={{ color: "#64748B" }}>Version</small>
                  <p style={{ margin: "2px 0 0 0", fontWeight: 600 }}>{viewPcb.version}</p>
                </div>
              </div>

              <div style={{ display: "flex", gap: "20px" }}>
                <div style={{ flex: 1 }}>
                  <small style={{ color: "#64748B" }}>Fabricant</small>
                  <p style={{ margin: "2px 0 0 0", fontWeight: 600 }}>{viewPcb.manufacturer}</p>
                </div>
                <div style={{ flex: 1 }}>
                  <small style={{ color: "#64748B" }}>Statut</small>
                  <p style={{ margin: "2px 0 0 0" }}>
                    <span className={viewPcb.status === "ACTIVE" ? "status active" : "status inactive"}>
                      {viewPcb.status}
                    </span>
                  </p>
                </div>
              </div>

              {viewPcb.description && (
                <div>
                  <small style={{ color: "#64748B" }}>Description</small>
                  <p style={{ margin: "2px 0 0 0", color: "#334155", lineHeight: 1.5 }}>
                    {viewPcb.description}
                  </p>
                </div>
              )}
            </div>

            <div className="modal-footer">
              <button className="cancel-btn" onClick={() => setViewPcb(null)}>
                Fermer
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}