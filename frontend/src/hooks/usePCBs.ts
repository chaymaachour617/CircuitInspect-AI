import { useState, useEffect, useCallback, useMemo } from "react";
import type { PCB, PCBInput } from "../types";
import pcbApi from "../api/pcbApi";

const INITIAL_MOCK_PCBS: PCB[] = [
  {
    id: 1,
    pcb_code: "PCB-001",
    model: "STM32 Controller",
    version: "V1.0",
    manufacturer: "STMicroelectronics",
    status: "ACTIVE",
    description: "Contrôleur principal STM32",
  },
  {
    id: 2,
    pcb_code: "PCB-002",
    model: "ESP32 Board",
    version: "V2.1",
    manufacturer: "Espressif",
    status: "ACTIVE",
    description: "Module Wi-Fi et Bluetooth ESP32",
  },
  {
    id: 3,
    pcb_code: "PCB-003",
    model: "Power Module",
    version: "V3.4",
    manufacturer: "Texas Instruments",
    status: "INACTIVE",
    description: "Alimentation régulée 12V / 5V",
  },
  {
    id: 4,
    pcb_code: "PCB-004",
    model: "Motor Driver",
    version: "V1.8",
    manufacturer: "Infineon",
    status: "ACTIVE",
    description: "Driver moteur pas-à-pas",
  },
];

export function usePCBs() {
  const [pcbs, setPcbs] = useState<PCB[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);
  const [searchTerm, setSearchTerm] = useState<string>("");
  const [statusFilter, setStatusFilter] = useState<string>("ALL");

  const fetchPCBs = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await pcbApi.getAll();
      setPcbs(data.length > 0 ? data : INITIAL_MOCK_PCBS);
    } catch (err: any) {
      console.warn("API Error, loading fallback mock data:", err.message);
      setPcbs(INITIAL_MOCK_PCBS);
      setError("Serveur hors-ligne. Utilisation des données locales.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchPCBs();
  }, [fetchPCBs]);

  const addPCB = async (input: PCBInput) => {
    setLoading(true);
    setError(null);
    try {
      const newPcb = await pcbApi.create(input);
      setPcbs((prev) => [newPcb, ...prev]);
      return newPcb;
    } catch (err: any) {
      // Fallback local addition if API fails
      const fallbackPcb: PCB = {
        id: Date.now(),
        ...input,
      };
      setPcbs((prev) => [fallbackPcb, ...prev]);
      return fallbackPcb;
    } finally {
      setLoading(false);
    }
  };

  const editPCB = async (id: number, input: Partial<PCBInput>) => {
    setLoading(true);
    setError(null);
    try {
      const updated = await pcbApi.update(id, input);
      setPcbs((prev) => prev.map((item) => (item.id === id ? updated : item)));
      return updated;
    } catch (err: any) {
      setPcbs((prev) =>
        prev.map((item) => (item.id === id ? { ...item, ...input } : item))
      );
    } finally {
      setLoading(false);
    }
  };

  const removePCB = async (id: number) => {
    setLoading(true);
    setError(null);
    try {
      await pcbApi.delete(id);
      setPcbs((prev) => prev.filter((item) => item.id !== id));
    } catch (err: any) {
      setPcbs((prev) => prev.filter((item) => item.id !== id));
    } finally {
      setLoading(false);
    }
  };

  const filteredPCBs = useMemo(() => {
    return pcbs.filter((pcb) => {
      const matchesSearch =
        pcb.pcb_code.toLowerCase().includes(searchTerm.toLowerCase()) ||
        pcb.model.toLowerCase().includes(searchTerm.toLowerCase()) ||
        pcb.manufacturer.toLowerCase().includes(searchTerm.toLowerCase());
      const matchesFilter =
        statusFilter === "ALL" || pcb.status === statusFilter;
      return matchesSearch && matchesFilter;
    });
  }, [pcbs, searchTerm, statusFilter]);

  const stats = useMemo(() => {
    const total = pcbs.length;
    const active = pcbs.filter((p) => p.status === "ACTIVE").length;
    const inactive = total - active;
    const activePercentage = total > 0 ? Math.round((active / total) * 100) : 0;
    const manufacturersCount = new Set(pcbs.map((p) => p.manufacturer)).size;

    return {
      total,
      active,
      inactive,
      activePercentage,
      manufacturersCount,
    };
  }, [pcbs]);

  return {
    pcbs: filteredPCBs,
    allPcbs: pcbs,
    loading,
    error,
    searchTerm,
    setSearchTerm,
    statusFilter,
    setStatusFilter,
    stats,
    fetchPCBs,
    addPCB,
    editPCB,
    removePCB,
  };
}
