import "./UploadCard.css";
import { UploadCloud, CheckCircle2, Image as ImageIcon } from "lucide-react";
import { useInspectionContext } from "../../../context/InspectionContext";

export default function UploadCard() {
  const {
    pcbImageFile,
    setPcbImageFile,
    pcbImagePreview,
    setPcbImagePreview,
    goldenImageFile,
    setGoldenImageFile,
    goldenImagePreview,
    setGoldenImagePreview,
  } = useInspectionContext();

  const handlePcbChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      const file = e.target.files[0];
      setPcbImageFile(file);
      setPcbImagePreview(URL.createObjectURL(file));
    }
  };

  const handleGoldenChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      const file = e.target.files[0];
      setGoldenImageFile(file);
      setGoldenImagePreview(URL.createObjectURL(file));
    }
  };

  return (
    <div className="upload-card">
      <UploadCloud size={50} style={{ color: "#2563EB" }} />

      <h2>Importer une image PCB</h2>

      <p>Déposez vos images (Carte PCB à inspecter et Golden Board de référence).</p>

      <div style={{ display: "flex", gap: "16px", marginTop: "16px", flexWrap: "wrap", justifyContent: "center" }}>
        {/* PCB Upload Button */}
        <label
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "8px",
            padding: "10px 18px",
            background: pcbImageFile ? "#10B981" : "#2563EB",
            color: "white",
            borderRadius: "10px",
            fontWeight: 600,
            cursor: "pointer",
            fontSize: "14px",
          }}
        >
          <input type="file" accept="image/*" onChange={handlePcbChange} style={{ display: "none" }} />
          {pcbImageFile ? (
            <>
              <CheckCircle2 size={18} />
              PCB: {pcbImageFile.name.slice(0, 15)}...
            </>
          ) : (
            <>
              <ImageIcon size={18} />
              Image PCB à inspecter *
            </>
          )}
        </label>

        {/* Golden Upload Button */}
        <label
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "8px",
            padding: "10px 18px",
            background: goldenImageFile ? "#10B981" : "#475569",
            color: "white",
            borderRadius: "10px",
            fontWeight: 600,
            cursor: "pointer",
            fontSize: "14px",
          }}
        >
          <input type="file" accept="image/*" onChange={handleGoldenChange} style={{ display: "none" }} />
          {goldenImageFile ? (
            <>
              <CheckCircle2 size={18} />
              Golden: {goldenImageFile.name.slice(0, 15)}...
            </>
          ) : (
            <>
              <ImageIcon size={18} />
              Golden Board (optionnel)
            </>
          )}
        </label>
      </div>

      {(pcbImagePreview || goldenImagePreview) && (
        <div style={{ display: "flex", gap: "20px", marginTop: "20px", justifyContent: "center" }}>
          {pcbImagePreview && (
            <div style={{ textAlign: "center" }}>
              <small style={{ color: "#64748B", display: "block", marginBottom: "4px" }}>PCB Inspecté</small>
              <img
                src={pcbImagePreview}
                alt="PCB Preview"
                style={{ width: "110px", height: "80px", objectFit: "cover", borderRadius: "8px", border: "2px solid #2563EB" }}
              />
            </div>
          )}
          {goldenImagePreview && (
            <div style={{ textAlign: "center" }}>
              <small style={{ color: "#64748B", display: "block", marginBottom: "4px" }}>Golden Board</small>
              <img
                src={goldenImagePreview}
                alt="Golden Preview"
                style={{ width: "110px", height: "80px", objectFit: "cover", borderRadius: "8px", border: "2px solid #10B981" }}
              />
            </div>
          )}
        </div>
      )}
    </div>
  );
}