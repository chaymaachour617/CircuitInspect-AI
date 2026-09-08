import axiosClient from "./axiosClient";
import type { ReportRecord } from "../types";

export const reportApi = {
  getAll: async (): Promise<ReportRecord[]> => {
    const response = await axiosClient.get<any[]>("/reports/");
    return response.data.map((r, i) => ({
      id: r.id ? `REP-${r.id}` : `REP-00${i + 1}`,
      pcb: r.pcb_code || `PCB-00${i + 1}`,
      date: r.created_at ? new Date(r.created_at).toLocaleDateString("fr-FR") : "28/08/2026",
      status: "Disponible",
      title: r.title || `Rapport Inspection PCB`,
      summary: r.summary || "Rapport détaillé d'inspection AOI avec détections YOLO et alignement géométrique.",
    }));
  },

  delete: async (id: string | number): Promise<void> => {
    const cleanId = String(id).replace("REP-", "");
    await axiosClient.delete(`/reports/${cleanId}`);
  },
};

export default reportApi;
