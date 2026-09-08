import axiosClient from "./axiosClient";

export interface LoginPayload {
  email: string;
  password: string;
}

export interface RegisterPayload {
  first_name: string;
  last_name: string;
  email: string;
  password: string;
  role?: "ADMIN" | "OPERATOR" | "ENGINEER";
}

export interface AuthTokenResponse {
  access_token: string;
  token_type: string;
}

export interface UserProfileResponse {
  id: number;
  first_name: string;
  last_name: string;
  email: string;
  role: string;
  is_active: boolean;
}

export const authApi = {
  login: async (payload: LoginPayload): Promise<AuthTokenResponse> => {
    const response = await axiosClient.post<AuthTokenResponse>("/auth/login", payload);
    return response.data;
  },

  register: async (payload: RegisterPayload): Promise<UserProfileResponse> => {
    const response = await axiosClient.post<UserProfileResponse>("/auth/register", payload);
    return response.data;
  },

  getMe: async (): Promise<UserProfileResponse> => {
    const response = await axiosClient.get<UserProfileResponse>("/auth/me");
    return response.data;
  },
};

export default authApi;
