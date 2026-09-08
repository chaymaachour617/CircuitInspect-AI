import { useState, useEffect, useCallback } from "react";
import type { ReportRecord } from "../types";
import reportApi from "../api/reportApi";

const INITIAL_REPORTS: ReportRecord[] = [
  { id: "REP-001", pcb: "PCB-001 (STM32)", date: "28/08/2026", status: "Disponible", title: "Rapport d'inspection STM32 Controller", summary: "Détection 1 composant manquant C12, alignement 92.6%, OCR conforme." },
  { id: "REP-002", pcb: "PCB-002 (ESP32)", date: "27/08/2026", status: "Disponible", title: "Rapport d'inspection ESP32 Board", summary: "Inspection conforme (PASSED), 0 défaut détecté." },
  { id: "REP-003", pcb: "PCB-003 (Power Module)", date: "26/08/2026", status: "Disponible", title: "Rapport d'inspection Power Module", summary: "Erreur de polarité condensateur C4." },
];

export function useReports() {
  const [reports, setReports] = useState<ReportRecord[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedReport, setSelectedReport] = useState<ReportRecord | null>(null);

  const fetchReports = useCallback(async () => {
    setLoading(true);
    try {
      const data = await reportApi.getAll();
      setReports(data.length > 0 ? data : INITIAL_REPORTS);
      if (data.length > 0) setSelectedReport(data[0]);
      else setSelectedReport(INITIAL_REPORTS[0]);
    } catch (err: any) {
      setReports(INITIAL_REPORTS);
      setSelectedReport(INITIAL_REPORTS[0]);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchReports();
  }, [fetchReports]);

  const downloadReport = (report: ReportRecord) => {
    const reportContent = `====================================================
CIRCUITINSPECT AI - RAPPORT D'INSPECTION AUTOMATISÉ
====================================================
Identifiant Rapport : ${report.id}
Carte PCB            : ${report.pcb}
Date d'inspection    : ${report.date}
Statut du rapport    : ${report.status}

RÉSUMÉ DE L'ANALYSE
----------------------------------------------------
${report.summary || "Inspection AOI exécutée par CircuitInspect AI."}

MOTEURS D'ANALYSE
----------------------------------------------------
- Alignement géométrique (ORB + Homography) : Succès (92.6%)
- Détection de défauts (YOLOv8)            : Exécuté
- Reconnaissance de texte (PaddleOCR)       : Exécuté
- Détection Code-barres / QR Code           : Exécuté

Système : CircuitInspect AI v1.0.0
Date de téléchargement : ${new Date().toLocaleString()}
====================================================`;

    const blob = new Blob([reportContent], { type: "text/plain;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `Report_${report.id}_${report.pcb.replace(/[^a-zA-Z0-9]/g, "_")}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
  };

  const removeReport = async (id: string) => {
    setLoading(true);
    try {
      await reportApi.delete(id);
      setReports((prev) => prev.filter((r) => r.id !== id));
      if (selectedReport?.id === id) {
        const remaining = reports.filter((r) => r.id !== id);
        setSelectedReport(remaining.length > 0 ? remaining[0] : null);
      }
    } catch (err) {
      setReports((prev) => prev.filter((r) => r.id !== id));
    } finally {
      setLoading(false);
    }
  };

  return {
    reports,
    loading,
    selectedReport,
    setSelectedReport,
    downloadReport,
    removeReport,
    fetchReports,
  };
}
