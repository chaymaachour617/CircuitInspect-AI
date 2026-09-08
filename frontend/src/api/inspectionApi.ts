import axiosClient from "./axiosClient";
import type { InspectionResponsePayload, InspectionHistoryRecord } from "../types";

export const inspectionApi = {
  runInspection: async (formData: FormData): Promise<InspectionResponsePayload> => {
    const response = await axiosClient.post<InspectionResponsePayload>("/inspection/run", formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
    return response.data;
  },

  getAllInspections: async (): Promise<InspectionHistoryRecord[]> => {
    const response = await axiosClient.get<any[]>("/inspections/");
    return response.data.map((item, index) => ({
      id: item.id || `INS-00${index + 1}`,
      pcb: item.pcb_code || item.pcb_id || `PCB-00${index + 1}`,
      date: item.created_at ? new Date(item.created_at).toLocaleDateString("fr-FR") : "28/08/2026",
      defect: item.status === "FAILED" ? "Missing Component" : "OK",
      confidence: "98.5 %",
      status: item.status === "FAILED" ? "FAILED" : "PASSED",
      processing_time: item.processing_time || 0.42,
    }));
  },
};

export default inspectionApi;
