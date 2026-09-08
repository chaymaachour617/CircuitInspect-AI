import "./AIInspection.css";
import { Bot, ScanSearch, QrCode, FileText } from "lucide-react";
import { useInspectionContext } from "../../../context/InspectionContext";

export default function AIInspection() {
  const { currentInspection } = useInspectionContext();

  const defects = currentInspection?.defects || [];

  // Extract OCR items safely
  let ocrItems: string[] = [];
  if (currentInspection?.ocr_result) {
    if (Array.isArray(currentInspection.ocr_result)) {
      ocrItems = currentInspection.ocr_result.map((item: any) => item.text || String(item));
    } else if (currentInspection.ocr_result.texts) {
      ocrItems = currentInspection.ocr_result.texts.map((item: any) => item.text || String(item));
    }
  }

  // Extract Barcodes safely
  let barcodes: string[] = [];
  if (currentInspection?.barcode_result) {
    if (Array.isArray(currentInspection.barcode_result)) {
      barcodes = currentInspection.barcode_result.map((item: any) => item.data || item.text || String(item));
    } else if ((currentInspection.barcode_result as any).barcodes) {
      barcodes = (currentInspection.barcode_result as any).barcodes.map((item: any) => item.data || item.text || String(item));
    }
  }

  return (
    <div className="ai-card">
      <div className="card-title">
        <Bot size={24} color="#2563EB" />
        <h2>Inspection IA</h2>
      </div>

      <div className="ai-section">
        <h3>
          <ScanSearch size={18} />
          Détection YOLO ({defects.length})
        </h3>
        {defects.length > 0 ? (
          defects.map((d, index) => (
            <div key={index} className="badge success" style={{ background: d.severity === "CRITICAL" || d.severity === "HIGH" ? "#FEF2F2" : "#F0FDF4", border: "1px solid #E2E8F0", marginBottom: "6px" }}>
              <span style={{ color: d.severity === "CRITICAL" || d.severity === "HIGH" ? "#991B1B" : "#166534", fontWeight: 600 }}>
                {d.name}
              </span>
              <span>{Math.round((d.confidence || 0.98) * 100)}%</span>
            </div>
          ))
        ) : (
          <p style={{ color: "#166534", fontSize: "14px" }}>Aucun défaut détecté (Carte conforme)</p>
        )}
      </div>

      <div className="ai-section">
        <h3>
          <FileText size={18} />
          OCR ({ocrItems.length})
        </h3>
        {ocrItems.length > 0 ? (
          <div className="ocr-list">
            {ocrItems.map((text, i) => (
              <span key={i}>{text}</span>
            ))}
          </div>
        ) : (
          <p style={{ color: "#64748B", fontSize: "14px" }}>Aucun texte extrait</p>
        )}
      </div>

      <div className="ai-section">
        <h3>
          <QrCode size={18} />
          Barcode / QR Code
        </h3>
        {barcodes.length > 0 ? (
          <div style={{ padding: "8px 12px", background: "#F1F5F9", borderRadius: "8px", fontFamily: "monospace", fontSize: "14px" }}>
            {barcodes.join(", ")}
          </div>
        ) : (
          <p style={{ color: "#64748B", fontSize: "14px" }}>Aucun QR Code détecté</p>
        )}
      </div>
    </div>
  );
}