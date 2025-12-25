import { Navigate, useRoutes } from "react-router-dom";

import { AppLayout } from "../components/AppLayout";
import { AdminRoute, ProtectedRoute, PublicRoute } from "./ProtectedRoute";
import { LoginPage } from "../pages/LoginPage";
import { DashboardPage } from "../pages/DashboardPage";
import { AdminsPage } from "../pages/AdminsPage";
import { UsersPage } from "../pages/UsersPage";
import { CategoriesPage } from "../pages/CategoriesPage";
import { ProductsPage } from "../pages/ProductsPage";
import { BillsPage } from "../pages/BillsPage";
import { StorefrontPage } from "../pages/StorefrontPage";
import { useAuth } from "../context/AuthContext";

const FallbackRedirect = () => {
    const { user } = useAuth();
    return <Navigate to={user ? "/" : "/login"} replace />;
};

export const AppRouter = () =>
    useRoutes([
        {
            element: <PublicRoute />,
            children: [
                { path: "/login", element: <LoginPage /> },
                { path: "*", element: <Navigate to="/login" replace /> },
            ],
        },
        {
            element: <ProtectedRoute />,
            children: [
                {
                    element: <AppLayout />,
                    children: [
                        { index: true, element: <DashboardPage /> },
                        { path: "store", element: <StorefrontPage /> },
                        {
                            element: <AdminRoute />,
                            children: [
                                { path: "admins", element: <AdminsPage /> },
                                { path: "users", element: <UsersPage /> },
                                { path: "categories", element: <CategoriesPage /> },
                                { path: "products", element: <ProductsPage /> },
                            ],
                        },
                        { path: "bills", element: <BillsPage /> },
                    ],
                },
            ],
        },
        { path: "*", element: <FallbackRedirect /> },
    ]);
