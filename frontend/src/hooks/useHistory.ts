import { useState, useEffect, useCallback, useMemo } from "react";
import type { InspectionHistoryRecord } from "../types";
import inspectionApi from "../api/inspectionApi";

const INITIAL_HISTORY: InspectionHistoryRecord[] = [
  { id: "INS-001", pcb: "PCB-001", date: "28/08/2026", defect: "Missing Component", confidence: "98.5 %", status: "FAILED" },
  { id: "INS-002", pcb: "PCB-002", date: "28/08/2026", defect: "OK", confidence: "99.6 %", status: "PASSED" },
  { id: "INS-003", pcb: "PCB-005", date: "27/08/2026", defect: "Wrong Component", confidence: "97.1 %", status: "FAILED" },
  { id: "INS-004", pcb: "PCB-010", date: "27/08/2026", defect: "Misalignment", confidence: "96.2 %", status: "FAILED" },
  { id: "INS-005", pcb: "PCB-021", date: "26/08/2026", defect: "OK", confidence: "99.8 %", status: "PASSED" },
  { id: "INS-006", pcb: "PCB-033", date: "25/08/2026", defect: "Solder Bridge", confidence: "98.1 %", status: "FAILED" },
  { id: "INS-007", pcb: "PCB-042", date: "24/08/2026", defect: "OK", confidence: "99.9 %", status: "PASSED" },
];

export function useHistory() {
  const [history, setHistory] = useState<InspectionHistoryRecord[]>([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState("");
  const [statusFilter, setStatusFilter] = useState("ALL");
  const [currentPage, setCurrentPage] = useState(1);
  const pageSize = 5;

  const fetchHistory = useCallback(async () => {
    setLoading(true);
    try {
      const data = await inspectionApi.getAllInspections();
      setHistory(data.length > 0 ? data : INITIAL_HISTORY);
    } catch (err: any) {
      setHistory(INITIAL_HISTORY);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchHistory();
  }, [fetchHistory]);

  const filteredHistory = useMemo(() => {
    return history.filter((item) => {
      const matchesSearch =
        String(item.id).toLowerCase().includes(searchTerm.toLowerCase()) ||
        String(item.pcb).toLowerCase().includes(searchTerm.toLowerCase()) ||
        String(item.defect).toLowerCase().includes(searchTerm.toLowerCase());
      const matchesFilter = statusFilter === "ALL" || item.status === statusFilter;
      return matchesSearch && matchesFilter;
    });
  }, [history, searchTerm, statusFilter]);

  const totalPages = Math.max(1, Math.ceil(filteredHistory.length / pageSize));

  const paginatedHistory = useMemo(() => {
    const start = (currentPage - 1) * pageSize;
    return filteredHistory.slice(start, start + pageSize);
  }, [filteredHistory, currentPage, pageSize]);

  const exportCSV = () => {
    const headers = "ID,PCB,Date,Defect,Confidence,Status\n";
    const rows = filteredHistory
      .map((i) => `${i.id},${i.pcb},${i.date},${i.defect},${i.confidence},${i.status}`)
      .join("\n");
    const blob = new Blob([headers + rows], { type: "text/csv;charset=utf-8;" });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.setAttribute("download", `inspection_history_${Date.now()}.csv`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  return {
    history: paginatedHistory,
    totalCount: filteredHistory.length,
    loading,
    searchTerm,
    setSearchTerm,
    statusFilter,
    setStatusFilter,
    currentPage,
    setCurrentPage,
    totalPages,
    exportCSV,
    fetchHistory,
  };
}
