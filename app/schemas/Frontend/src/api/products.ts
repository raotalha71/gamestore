import { apiClient } from "./client";
import type {
    Product,
    ProductCreatePayload,
    ProductLog,
    ProductUpdatePayload,
} from "../types";

export interface ProductQueryOptions {
    categoryId?: number;
    isActive?: boolean;
    isFeatured?: boolean;
    limit?: number;
}

export const fetchProducts = async (options: ProductQueryOptions = {}): Promise<Product[]> => {
    const params: Record<string, unknown> = {};
    if (options.categoryId !== undefined) params.category_id = options.categoryId;
    if (options.isActive !== undefined) params.is_active = options.isActive;
    if (options.isFeatured !== undefined) params.is_featured = options.isFeatured;
    if (options.limit !== undefined) params.limit = options.limit;

    const response = await apiClient.get<Product[]>("/products", {
        params: Object.keys(params).length ? params : undefined,
    });
    return response.data;
};

export const createProduct = async (payload: ProductCreatePayload): Promise<Product> => {
    const response = await apiClient.post<Product>("/products", payload);
    return response.data;
};

export const updateProduct = async (
    prodId: number,
    payload: ProductUpdatePayload,
): Promise<Product> => {
    const response = await apiClient.put<Product>(`/products/${prodId}`, payload);
    return response.data;
};

export const deleteProduct = async (prodId: number): Promise<void> => {
    await apiClient.delete(`/products/${prodId}`);
};

export const fetchProductLogs = async (): Promise<ProductLog[]> => {
    const response = await apiClient.get<ProductLog[]>("/products/logs");
    return response.data;
};
