import { apiClient } from "./client";
import type {
    Order,
    OrderListItem,
    OrderPayload,
    OrderStatusPayload,
} from "../types";

export const createOrder = async (payload: OrderPayload): Promise<Order> => {
    const response = await apiClient.post<Order>("/orders", payload);
    return response.data;
};

export const fetchOrders = async (
    params?: { user_id?: number; status?: string },
): Promise<OrderListItem[]> => {
    const response = await apiClient.get<OrderListItem[]>("/orders", {
        params: params ?? {},
    });
    return response.data;
};

export const fetchOrder = async (orderId: number): Promise<Order> => {
    const response = await apiClient.get<Order>(`/orders/${orderId}`);
    return response.data;
};

export const updateOrderStatus = async (
    orderId: number,
    payload: OrderStatusPayload,
): Promise<Order> => {
    const response = await apiClient.put<Order>(
        `/orders/${orderId}/status`,
        payload,
    );
    return response.data;
};
