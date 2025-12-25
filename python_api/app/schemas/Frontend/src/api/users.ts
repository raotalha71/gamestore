import { apiClient } from "./client";
import type {
    AppUser,
    UserCreatePayload,
    UserLog,
    UserUpdatePayload,
} from "../types";

export const fetchUsers = async (): Promise<AppUser[]> => {
    const response = await apiClient.get<AppUser[]>("/users");
    return response.data;
};

export const createUser = async (payload: UserCreatePayload): Promise<AppUser> => {
    const response = await apiClient.post<AppUser>("/users", payload);
    return response.data;
};

export const updateUser = async (
    userId: number,
    payload: UserUpdatePayload,
): Promise<AppUser> => {
    const response = await apiClient.put<AppUser>(`/users/${userId}`, payload);
    return response.data;
};

export const deleteUser = async (userId: number): Promise<void> => {
    await apiClient.delete(`/users/${userId}`);
};

export const fetchUserLogs = async (): Promise<UserLog[]> => {
    const response = await apiClient.get<UserLog[]>("/users/logs");
    return response.data;
};
