import { apiClient } from "./client";
import type { Bill, BillCreatePayload, BillLog } from "../types";

export const fetchBills = async (): Promise<Bill[]> => {
    const response = await apiClient.get<Bill[]>("/bills");
    return response.data;
};

export const createBill = async (payload: BillCreatePayload): Promise<Bill> => {
    const response = await apiClient.post<Bill>("/bills", payload);
    return response.data;
};

export const fetchBillLogs = async (): Promise<BillLog[]> => {
    const response = await apiClient.get<BillLog[]>("/bills/logs");
    return response.data;
};
