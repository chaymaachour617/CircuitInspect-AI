import "./DocumentTable.css";
import { Eye, Download, FileText } from "lucide-react";
import { useState } from "react";

const docs = [
  { name: "STM32 Datasheet.pdf", type: "Datasheet", date: "28/08/2026", desc: "Spécifications techniques et brochage du microcontrôleur STM32F4." },
  { name: "PCB BOM.xlsx", type: "BOM", date: "27/08/2026", desc: "Nomenclature complète des composants de la carte de contrôle." },
  { name: "Circuit Diagram.pdf", type: "Schéma", date: "25/08/2026", desc: "Schéma de câblage et typon de la carte principale." },
  { name: "Assembly Guide.pdf", type: "Manuel", date: "24/08/2026", desc: "Guide d'assemblage et instructions d'inspection AOI." },
];

export default function DocumentTable() {
  const [selectedDoc, setSelectedDoc] = useState<typeof docs[0] | null>(null);

  const handleDownload = (docName: string) => {
    const textContent = `====================================================
CIRCUITINSPECT AI - DOCUMENTATION TECHNIQUE
====================================================
Document : ${docName}
Système  : CircuitInspect AI v1.0.0
Date     : ${new Date().toLocaleString()}
====================================================`;
    const blob = new Blob([textContent], { type: "text/plain;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = docName;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
  };

  return (
    <div className="document-table">
      <table>
        <thead>
          <tr>
            <th>Document</th>
            <th>Type</th>
            <th>Date</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {docs.map((doc) => (
            <tr key={doc.name}>
              <td>
                <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
                  <FileText size={18} color="#2563EB" />
                  <strong>{doc.name}</strong>
                </div>
              </td>
              <td>{doc.type}</td>
              <td>{doc.date}</td>
              <td>
                <div style={{ display: "flex", gap: "10px" }}>
                  <button
                    onClick={() => setSelectedDoc(doc)}
                    style={{ background: "none", border: "none", color: "#2563EB", cursor: "pointer" }}
                    title="Consulter"
                  >
                    <Eye size={18} />
                  </button>
                  <button
                    onClick={() => handleDownload(doc.name)}
                    style={{ background: "none", border: "none", color: "#10B981", cursor: "pointer" }}
                    title="Télécharger"
                  >
                    <Download size={18} />
                  </button>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      {selectedDoc && (
        <div className="modal-overlay">
          <div className="pcb-modal" style={{ maxWidth: "500px" }}>
            <div className="modal-header">
              <h2>{selectedDoc.name}</h2>
              <button onClick={() => setSelectedDoc(null)} type="button">
                &times;
              </button>
            </div>
            <div style={{ padding: "20px 24px" }}>
              <p style={{ color: "#64748B", marginBottom: "8px" }}>Type: {selectedDoc.type} | Date: {selectedDoc.date}</p>
              <p style={{ color: "#334155", lineHeight: 1.6 }}>{selectedDoc.desc}</p>
            </div>
            <div className="modal-footer">
              <button className="cancel-btn" onClick={() => setSelectedDoc(null)}>
                Fermer
              </button>
              <button
                className="save-btn"
                onClick={() => {
                  handleDownload(selectedDoc.name);
                  setSelectedDoc(null);
                }}
              >
                Télécharger
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}