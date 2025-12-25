import { useMemo } from "react";
import { useQuery } from "@tanstack/react-query";

import { fetchBillLogs, fetchBills } from "../api/bills";
import { fetchOrders } from "../api/orders";
import { PageHeader } from "../components/PageHeader";
import { Card } from "../components/Card";
import { DataTable } from "../components/DataTable";
import type { Column } from "../components/DataTable";
import { LoadingState } from "../components/LoadingState";
import { ErrorMessage } from "../components/ErrorMessage";
import { getErrorMessage } from "../api/client";
import type { Bill, BillLog, OrderListItem } from "../types";
import { useAuth } from "../context/AuthContext";

export const BillsPage = () => {
    const { isAdmin, user } = useAuth();

    const billsQuery = useQuery({
        queryKey: ["bills"],
        queryFn: fetchBills,
        enabled: isAdmin,
    });
    const ordersQuery = useQuery({
        queryKey: ["orders", user?.user_id],
        queryFn: () => {
            if (!user?.user_id) {
                throw new Error("User identifier unavailable");
            }
            return fetchOrders({ user_id: user.user_id });
        },
        enabled: !isAdmin && Boolean(user?.user_id),
    });
    const logsQuery = useQuery({
        queryKey: ["bill-logs"],
        queryFn: fetchBillLogs,
        enabled: isAdmin,
    });

    const parseAmount = (value: unknown): number => {
        const parsed = typeof value === "number" ? value : Number(value ?? 0);
        return Number.isFinite(parsed) ? parsed : 0;
    };

    const totalRevenue = useMemo(
        () => billsQuery.data?.reduce((sum, bill) => sum + parseAmount(bill.total_amt), 0) ?? 0,
        [billsQuery.data],
    );
    const totalSpent = useMemo(
        () => ordersQuery.data?.reduce((sum, order) => sum + parseAmount(order.total_amount), 0) ?? 0,
        [ordersQuery.data],
    );

    const columns: Column<Bill>[] = [
        { header: "Bill ID", render: (bill) => bill.bill_id },
        { header: "User", render: (bill) => bill.user_id },
        {
            header: "Sale Date",
            render: (bill) => new Date(bill.sell_date).toLocaleDateString(),
        },
        {
            header: "Amount",
            render: (bill) => `$${parseAmount(bill.total_amt).toFixed(2)}`,
        },
    ];

    const logColumns: Column<BillLog>[] = [
        { header: "Log ID", render: (log) => log.log_id },
        {
            header: "Bill",
            render: (log) => log.bill_id,
        },
        {
            header: "Action",
            render: (log) => log.action_type,
        },
        {
            header: "Timestamp",
            render: (log) => new Date(log.action_time).toLocaleString(),
        },
    ];

    const orderColumns: Column<OrderListItem>[] = [
        { header: "Order", render: (order) => order.order_id },
        {
            header: "Status",
            render: (order) => `${order.status} · ${order.payment_status}`,
        },
        {
            header: "Placed",
            render: (order) => new Date(order.created_at).toLocaleString(),
        },
        {
            header: "Total",
            render: (order) => `$${parseAmount(order.total_amount).toFixed(2)}`,
        },
    ];

    const queryError = billsQuery.error ? getErrorMessage(billsQuery.error) : null;
    const logsError = logsQuery.error ? getErrorMessage(logsQuery.error) : null;
    const ordersError = ordersQuery.error ? getErrorMessage(ordersQuery.error) : null;
    const errorMessage = queryError ?? logsError ?? ordersError;

    return (
        <div>
            <PageHeader
                title={isAdmin ? "Billing" : "Purchase History"}
                description={
                    isAdmin
                        ? "Track invoices issued through the point-of-sale system."
                        : "Review the orders you have placed through the storefront."
                }
            />
            {(isAdmin ? billsQuery.isLoading : ordersQuery.isLoading) ? <LoadingState /> : null}
            <ErrorMessage message={errorMessage} />
            <div className="dashboard-grid">
                {isAdmin ? (
                    <>
                        <Card title="Summary">
                            <ul className="stat-list">
                                <li>
                                    <span>Total revenue</span>
                                    <strong>${totalRevenue.toFixed(2)}</strong>
                                </li>
                                <li>
                                    <span>Total bills</span>
                                    <strong>{billsQuery.data?.length ?? 0}</strong>
                                </li>
                            </ul>
                        </Card>
                        <Card title="Invoices">
                            {billsQuery.data ? (
                                <DataTable data={billsQuery.data} columns={columns} emptyMessage="No bills recorded." />
                            ) : null}
                        </Card>
                        {logsQuery.data && logsQuery.data.length > 0 ? (
                            <Card title="Recent Activity">
                                <DataTable
                                    data={logsQuery.data.slice(0, 10)}
                                    columns={logColumns}
                                    emptyMessage="No log entries."
                                />
                            </Card>
                        ) : null}
                    </>
                ) : (
                    <>
                        <Card title="Summary">
                            <ul className="stat-list">
                                <li>
                                    <span>Total spent</span>
                                    <strong>${totalSpent.toFixed(2)}</strong>
                                </li>
                                <li>
                                    <span>Orders placed</span>
                                    <strong>{ordersQuery.data?.length ?? 0}</strong>
                                </li>
                            </ul>
                        </Card>
                        <Card title="Orders">
                            {ordersQuery.data ? (
                                <DataTable
                                    data={ordersQuery.data}
                                    columns={orderColumns}
                                    emptyMessage="No orders recorded yet."
                                />
                            ) : null}
                        </Card>
                    </>
                )}
            </div>
        </div>
    );
};
