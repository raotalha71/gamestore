import { useMemo } from "react";
import { useQuery } from "@tanstack/react-query";

import { fetchAppInfo } from "../api/appInfo";
import { fetchProducts } from "../api/products";
import { fetchCategories } from "../api/categories";
import { fetchUsers } from "../api/users";
import { fetchBills } from "../api/bills";
import { fetchOrders } from "../api/orders";
import { PageHeader } from "../components/PageHeader";
import { Card } from "../components/Card";
import { LoadingState } from "../components/LoadingState";
import { ErrorMessage } from "../components/ErrorMessage";
import { useAuth } from "../context/AuthContext";
import { getErrorMessage } from "../api/client";

export const DashboardPage = () => {
    const { isAdmin, user } = useAuth();

    const appInfoQuery = useQuery({ queryKey: ["app-info"], queryFn: fetchAppInfo });
    const productsQuery = useQuery({ queryKey: ["products"], queryFn: () => fetchProducts(), enabled: isAdmin });
    const categoriesQuery = useQuery({ queryKey: ["categories"], queryFn: fetchCategories, enabled: isAdmin });
    const usersQuery = useQuery({ queryKey: ["users"], queryFn: fetchUsers, enabled: isAdmin });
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

    const parseAmount = (value: unknown): number => {
        const parsed = typeof value === "number" ? value : Number(value ?? 0);
        return Number.isFinite(parsed) ? parsed : 0;
    };

    const loading =
        appInfoQuery.isLoading ||
        (isAdmin
            ? billsQuery.isLoading || productsQuery.isLoading || categoriesQuery.isLoading || usersQuery.isLoading
            : ordersQuery.isLoading);

    const firstError =
        appInfoQuery.error ??
        (isAdmin
            ? productsQuery.error ?? categoriesQuery.error ?? usersQuery.error ?? billsQuery.error
            : ordersQuery.error) ??
        null;

    const errorMessage = firstError ? getErrorMessage(firstError) : null;

    const recentBills = billsQuery.data?.slice(0, 5) ?? [];
    const userOrders = ordersQuery.data ?? [];
    const recentOrders = userOrders.slice(0, 5);
    const totalSpent = useMemo(
        () => userOrders.reduce((sum, order) => sum + parseAmount(order.total_amount), 0),
        [userOrders],
    );

    return (
        <div>
            <PageHeader
                title="Overview"
                description="Monitor key metrics of your game store operations."
            />
            {loading ? <LoadingState /> : null}
            {errorMessage ? <ErrorMessage message={errorMessage} /> : null}
            <div className="dashboard-grid">
                {appInfoQuery.data ? (
                    <Card title="Application Info">
                        <dl className="description-list">
                            <div>
                                <dt>Product</dt>
                                <dd>{appInfoQuery.data.product_name}</dd>
                            </div>
                            <div>
                                <dt>Version</dt>
                                <dd>{appInfoQuery.data.version}</dd>
                            </div>
                            <div>
                                <dt>Company</dt>
                                <dd>{appInfoQuery.data.company}</dd>
                            </div>
                            {appInfoQuery.data.description ? (
                                <div>
                                    <dt>Description</dt>
                                    <dd>{appInfoQuery.data.description}</dd>
                                </div>
                            ) : null}
                        </dl>
                    </Card>
                ) : null}
                {isAdmin ? (
                    <Card title="Inventory Snapshot">
                        <ul className="stat-list">
                            <li>
                                <span>Products</span>
                                <strong>{productsQuery.data?.length ?? 0}</strong>
                            </li>
                            <li>
                                <span>Categories</span>
                                <strong>{categoriesQuery.data?.length ?? 0}</strong>
                            </li>
                            <li>
                                <span>Registered Users</span>
                                <strong>{usersQuery.data?.length ?? 0}</strong>
                            </li>
                        </ul>
                    </Card>
                ) : null}
                {isAdmin ? (
                    <Card title="Recent Bills">
                        <p className="muted">
                            Showing the last {Math.min(5, billsQuery.data?.length ?? 0)} bills recorded in the system.
                        </p>
                        <ul className="bill-list">
                            {recentBills.length > 0 ? (
                                recentBills.map((bill) => (
                                    <li key={bill.bill_id}>
                                        <span>
                                            #{bill.bill_id} · {bill.user_id}
                                        </span>
                                        <strong>${parseAmount(bill.total_amt).toFixed(2)}</strong>
                                    </li>
                                ))
                            ) : (
                                <li>No bills recorded yet.</li>
                            )}
                        </ul>
                    </Card>
                ) : (
                    <>
                        <Card title="Spending Snapshot">
                            <ul className="stat-list">
                                <li>
                                    <span>Orders placed</span>
                                    <strong>{userOrders.length}</strong>
                                </li>
                                <li>
                                    <span>Total spent</span>
                                    <strong>${totalSpent.toFixed(2)}</strong>
                                </li>
                            </ul>
                        </Card>
                        <Card title="Recent Orders">
                            <p className="muted">
                                Showing the last {Math.min(5, userOrders.length)} orders you have placed.
                            </p>
                            <ul className="bill-list">
                                {recentOrders.length > 0 ? (
                                    recentOrders.map((order) => (
                                        <li key={order.order_id}>
                                            <span>#{order.order_id}</span>
                                            <strong>${parseAmount(order.total_amount).toFixed(2)}</strong>
                                        </li>
                                    ))
                                ) : (
                                    <li>No orders recorded yet.</li>
                                )}
                            </ul>
                        </Card>
                    </>
                )}
            </div>
        </div>
    );
};
