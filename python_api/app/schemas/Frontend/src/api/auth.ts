import { apiClient } from "./client";
import type { LoginPayload, LoginResponse } from "../types";

export const login = async (payload: LoginPayload): Promise<LoginResponse> => {
    const response = await apiClient.post<LoginResponse>("/auth/login", payload);
    return response.data;
};
