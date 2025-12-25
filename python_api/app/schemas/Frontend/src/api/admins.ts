import { apiClient } from "./client";
import type {
    Admin,
    AdminCreatePayload,
    AdminLog,
    AdminUpdatePayload,
} from "../types";

export const fetchAdmins = async (): Promise<Admin[]> => {
    const response = await apiClient.get<Admin[]>("/admins");
    return response.data;
};

export const createAdmin = async (payload: AdminCreatePayload): Promise<Admin> => {
    const response = await apiClient.post<Admin>("/admins", payload);
    return response.data;
};

export const updateAdmin = async (
    adminId: string,
    payload: AdminUpdatePayload,
): Promise<Admin> => {
    const response = await apiClient.put<Admin>(`/admins/${adminId}`, payload);
    return response.data;
};

export const deleteAdmin = async (adminId: string): Promise<void> => {
    await apiClient.delete(`/admins/${adminId}`);
};

export const fetchAdminLogs = async (): Promise<AdminLog[]> => {
    const response = await apiClient.get<AdminLog[]>("/admins/logs");
    return response.data;
};
