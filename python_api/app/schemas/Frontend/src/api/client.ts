import axios from "axios";

import { config } from "../config";

export const apiClient = axios.create({
    baseURL: config.apiUrl,
    headers: {
        "Content-Type": "application/json",
    },
});

export interface ApiError {
    detail?: string | Record<string, unknown>;
    message?: string;
}

export const getErrorMessage = (error: unknown): string => {
    if (axios.isAxiosError(error)) {
        const data = error.response?.data as ApiError | undefined;
        if (typeof data === "string") {
            return data;
        }
        if (data?.detail) {
            return typeof data.detail === "string"
                ? data.detail
                : JSON.stringify(data.detail);
        }
        if (data?.message) {
            return data.message;
        }
        return error.message;
    }
    if (error instanceof Error) {
        return error.message;
    }
    return "Unexpected error";
};
