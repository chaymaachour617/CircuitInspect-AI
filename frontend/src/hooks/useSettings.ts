import { useState, useEffect } from "react";
import type { SystemSettings } from "../types";

const DEFAULT_SETTINGS: SystemSettings = {
  backendUrl: "http://localhost:8000",
  yoloModel: "YOLOv8",
  ocrEngine: "PaddleOCR",
  language: "Français",
};

export function useSettings() {
  const [settings, setSettings] = useState<SystemSettings>(() => {
    const saved = localStorage.getItem("circuitinspect_settings");
    return saved ? JSON.parse(saved) : DEFAULT_SETTINGS;
  });

  const [saving, setSaving] = useState(false);
  const [savedMsg, setSavedMsg] = useState<string | null>(null);

  const saveSettings = (newSettings: SystemSettings) => {
    setSaving(true);
    setSavedMsg(null);
    try {
      localStorage.setItem("circuitinspect_settings", JSON.stringify(newSettings));
      setSettings(newSettings);
      setSavedMsg("Paramètres enregistrés avec succès !");
      setTimeout(() => setSavedMsg(null), 3000);
    } catch (err: any) {
      console.error("Failed to save settings", err);
    } finally {
      setSaving(false);
    }
  };

  return {
    settings,
    saving,
    savedMsg,
    saveSettings,
  };
}
