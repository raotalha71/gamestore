import { apiClient } from "./client";
import type { AppInfo } from "../types";

export const fetchAppInfo = async (): Promise<AppInfo> => {
    const response = await apiClient.get<AppInfo>("/app-info");
    return response.data;
};
