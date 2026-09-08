import "./PCBForm.css";
import { useState, useEffect } from "react";
import { X, Loader2 } from "lucide-react";
import type { PCB, PCBInput } from "../../types";

interface Props {
  onClose: () => void;
  onSubmit: (data: PCBInput) => Promise<void> | void;
  initialData?: PCB | null;
}

export default function PCBForm({ onClose, onSubmit, initialData }: Props) {
  const [pcbCode, setPcbCode] = useState(initialData?.pcb_code || "");
  const [model, setModel] = useState(initialData?.model || "");
  const [version, setVersion] = useState(initialData?.version || "");
  const [manufacturer, setManufacturer] = useState(initialData?.manufacturer || "");
  const [description, setDescription] = useState(initialData?.description || "");
  const [status, setStatus] = useState<"ACTIVE" | "INACTIVE">(
    initialData?.status === "INACTIVE" ? "INACTIVE" : "ACTIVE"
  );
  const [submitting, setSubmitting] = useState(false);
  const [formError, setFormError] = useState<string | null>(null);

  useEffect(() => {
    if (initialData) {
      setPcbCode(initialData.pcb_code);
      setModel(initialData.model);
      setVersion(initialData.version);
      setManufacturer(initialData.manufacturer);
      setDescription(initialData.description || "");
      setStatus(initialData.status === "INACTIVE" ? "INACTIVE" : "ACTIVE");
    }
  }, [initialData]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!pcbCode.trim() || !model.trim() || !version.trim() || !manufacturer.trim()) {
      setFormError("Veuillez remplir tous les champs obligatoires.");
      return;
    }

    setSubmitting(true);
    setFormError(null);

    try {
      await onSubmit({
        pcb_code: pcbCode.trim(),
        model: model.trim(),
        version: version.trim(),
        manufacturer: manufacturer.trim(),
        description: description.trim(),
        status,
      });
      onClose();
    } catch (err: any) {
      setFormError(err.message || "Impossible d'enregistrer la carte PCB.");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="modal-overlay">
      <div className="pcb-modal">
        <div className="modal-header">
          <h2>{initialData ? "Modifier la carte PCB" : "Nouveau PCB"}</h2>
          <button onClick={onClose} type="button">
            <X size={22} />
          </button>
        </div>

        {formError && (
          <div
            style={{
              padding: "10px 14px",
              background: "#FEF2F2",
              border: "1px solid #FCA5A5",
              color: "#991B1B",
              borderRadius: "8px",
              margin: "0 24px 12px 24px",
              fontSize: "14px",
            }}
          >
            {formError}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="form-grid">
            <div>
              <label style={{ fontSize: "13px", fontWeight: 600, color: "#475569" }}>Code PCB *</label>
              <input
                placeholder="ex: PCB-001"
                value={pcbCode}
                onChange={(e) => setPcbCode(e.target.value)}
                disabled={!!initialData}
                required
              />
            </div>

            <div>
              <label style={{ fontSize: "13px", fontWeight: 600, color: "#475569" }}>Modèle *</label>
              <input
                placeholder="ex: STM32 Controller"
                value={model}
                onChange={(e) => setModel(e.target.value)}
                required
              />
            </div>

            <div>
              <label style={{ fontSize: "13px", fontWeight: 600, color: "#475569" }}>Version *</label>
              <input
                placeholder="ex: V1.0"
                value={version}
                onChange={(e) => setVersion(e.target.value)}
                required
              />
            </div>

            <div>
              <label style={{ fontSize: "13px", fontWeight: 600, color: "#475569" }}>Fabricant *</label>
              <input
                placeholder="ex: STMicroelectronics"
                value={manufacturer}
                onChange={(e) => setManufacturer(e.target.value)}
                required
              />
            </div>

            <div style={{ gridColumn: "1 / -1" }}>
              <label style={{ fontSize: "13px", fontWeight: 600, color: "#475569" }}>Description</label>
              <textarea
                placeholder="Description détaillée de la carte..."
                value={description}
                onChange={(e) => setDescription(e.target.value)}
              />
            </div>

            <div style={{ gridColumn: "1 / -1" }}>
              <label style={{ fontSize: "13px", fontWeight: 600, color: "#475569" }}>Statut</label>
              <select
                value={status}
                onChange={(e) => setStatus(e.target.value as "ACTIVE" | "INACTIVE")}
              >
                <option value="ACTIVE">ACTIVE</option>
                <option value="INACTIVE">INACTIVE</option>
              </select>
            </div>
          </div>

          <div className="modal-footer">
            <button className="cancel-btn" type="button" onClick={onClose} disabled={submitting}>
              Annuler
            </button>
            <button className="save-btn" type="submit" disabled={submitting}>
              {submitting ? (
                <>
                  <Loader2 size={18} style={{ animation: "spin 1s linear infinite" }} />
                  Enregistrement...
                </>
              ) : (
                "Enregistrer"
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}