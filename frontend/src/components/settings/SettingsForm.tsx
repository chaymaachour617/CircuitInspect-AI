import "./SettingsForm.css";
import { useState } from "react";
import { useSettings } from "../../hooks/useSettings";
import { Loader2, Check } from "lucide-react";

export default function SettingsForm() {
  const { settings, saving, savedMsg, saveSettings } = useSettings();

  const [backendUrl, setBackendUrl] = useState(settings.backendUrl);
  const [yoloModel, setYoloModel] = useState(settings.yoloModel);
  const [ocrEngine, setOcrEngine] = useState(settings.ocrEngine);
  const [language, setLanguage] = useState(settings.language);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    saveSettings({
      backendUrl,
      yoloModel,
      ocrEngine,
      language,
    });
  };

  return (
    <div className="settings-form">
      <h2>Configuration Système</h2>

      {savedMsg && (
        <div
          style={{
            padding: "10px 16px",
            background: "#F0FDF4",
            border: "1px solid #86EFAC",
            color: "#166534",
            borderRadius: "8px",
            marginBottom: "16px",
            fontSize: "14px",
            display: "flex",
            alignItems: "center",
            gap: "8px",
          }}
        >
          <Check size={18} />
          {savedMsg}
        </div>
      )}

      <form onSubmit={handleSubmit}>
        <div className="grid">
          <div>
            <label>Adresse Backend</label>
            <input
              type="text"
              value={backendUrl}
              onChange={(e) => setBackendUrl(e.target.value)}
              required
            />
          </div>

          <div>
            <label>Modèle YOLO</label>
            <input
              type="text"
              value={yoloModel}
              onChange={(e) => setYoloModel(e.target.value)}
              required
            />
          </div>

          <div>
            <label>Moteur OCR</label>
            <input
              type="text"
              value={ocrEngine}
              onChange={(e) => setOcrEngine(e.target.value)}
              required
            />
          </div>

          <div>
            <label>Langue d'affichage</label>
            <select value={language} onChange={(e) => setLanguage(e.target.value)}>
              <option value="Français">Français</option>
              <option value="English">English</option>
            </select>
          </div>
        </div>

        <button type="submit" disabled={saving} style={{ cursor: "pointer", marginTop: "20px" }}>
          {saving ? (
            <>
              <Loader2 size={18} style={{ animation: "spin 1s linear infinite" }} />
              Enregistrement...
            </>
          ) : (
            "Enregistrer la configuration"
          )}
        </button>
      </form>
    </div>
  );
}