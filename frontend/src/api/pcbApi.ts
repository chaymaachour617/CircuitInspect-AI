import axiosClient from "./axiosClient";
import type { PCB, PCBInput } from "../types";

export const pcbApi = {
  getAll: async (): Promise<PCB[]> => {
    const response = await axiosClient.get<PCB[]>("/pcbs/");
    return response.data;
  },

  getById: async (id: number): Promise<PCB> => {
    const response = await axiosClient.get<PCB>(`/pcbs/${id}`);
    return response.data;
  },

  create: async (pcbData: PCBInput): Promise<PCB> => {
    const response = await axiosClient.post<PCB>("/pcbs/", pcbData);
    return response.data;
  },

  update: async (id: number, pcbData: Partial<PCBInput>): Promise<PCB> => {
    const response = await axiosClient.put<PCB>(`/pcbs/${id}`, pcbData);
    return response.data;
  },

  delete: async (id: number): Promise<{ message: string }> => {
    const response = await axiosClient.delete<{ message: string }>(`/pcbs/${id}`);
    return response.data;
  },
};

export default pcbApi;
