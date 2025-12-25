import { NavLink, Outlet } from "react-router-dom";

import { useAuth } from "../context/AuthContext";

const getLinkClass = ({ isActive }: { isActive: boolean }) =>
    `nav-link${isActive ? " nav-link--active" : ""}`;

export const AppLayout = () => {
    const { user, logout, isAdmin } = useAuth();

    return (
        <div className="app-shell">
            <header className="app-shell__header">
                <div className="app-shell__header-content">
                    <div className="app-shell__branding">
                        <NavLink to="/" className="app-shell__title">
                            Game Store Console
                        </NavLink>
                        {user?.full_name && (
                            <p className="app-shell__subtitle">Welcome, {user.full_name}</p>
                        )}
                    </div>
                    <nav className="app-shell__nav">
                        <NavLink to="/" className={getLinkClass} end>
                            Dashboard
                        </NavLink>
                        <NavLink to="/store" className={getLinkClass}>
                            Storefront
                        </NavLink>
                        {isAdmin && (
                            <>
                                <NavLink to="/admins" className={getLinkClass}>
                                    Admins
                                </NavLink>
                                <NavLink to="/users" className={getLinkClass}>
                                    Users
                                </NavLink>
                                <NavLink to="/categories" className={getLinkClass}>
                                    Categories
                                </NavLink>
                                <NavLink to="/products" className={getLinkClass}>
                                    Products
                                </NavLink>
                            </>
                        )}
                        <NavLink to="/bills" className={getLinkClass}>
                            {isAdmin ? "Billing" : "My Orders"}
                        </NavLink>
                        <button type="button" onClick={logout} className="app-shell__logout">
                            Sign out
                        </button>
                    </nav>
                </div>
            </header>
            <main className="app-shell__main">
                <Outlet />
            </main>
        </div>
    );
};
