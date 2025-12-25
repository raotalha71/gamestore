import { apiClient } from "./client";
import type {
    Category,
    CategoryCreatePayload,
    CategoryLog,
    CategoryUpdatePayload,
} from "../types";

export const fetchCategories = async (): Promise<Category[]> => {
    const response = await apiClient.get<Category[]>("/categories");
    return response.data;
};

export const createCategory = async (payload: CategoryCreatePayload): Promise<Category> => {
    const response = await apiClient.post<Category>("/categories", payload);
    return response.data;
};

export const updateCategory = async (
    catId: number,
    payload: CategoryUpdatePayload,
): Promise<Category> => {
    const response = await apiClient.put<Category>(`/categories/${catId}`, payload);
    return response.data;
};

export const deleteCategory = async (catId: number): Promise<void> => {
    await apiClient.delete(`/categories/${catId}`);
};

export const fetchCategoryLogs = async (): Promise<CategoryLog[]> => {
    const response = await apiClient.get<CategoryLog[]>("/categories/logs");
    return response.data;
};
