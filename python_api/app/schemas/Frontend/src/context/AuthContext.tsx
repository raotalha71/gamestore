import { createContext, useContext, useEffect, useMemo, useState } from "react";
import type { ReactNode } from "react";

import type { LoginResponse } from "../types";

interface AuthContextValue {
    user: LoginResponse | null;
    login: (payload: LoginResponse) => void;
    logout: () => void;
    isAdmin: boolean;
}

const AuthContext = createContext<AuthContextValue | undefined>(undefined);

const STORAGE_KEY = "game-store-auth";

export const AuthProvider = ({ children }: { children: ReactNode }) => {
    const [user, setUser] = useState<LoginResponse | null>(() => {
        const stored = localStorage.getItem(STORAGE_KEY);
        if (!stored) {
            return null;
        }
        try {
            return JSON.parse(stored) as LoginResponse;
        } catch (error) {
            console.warn("Failed to parse stored auth payload", error);
            return null;
        }
    });

    useEffect(() => {
        if (user) {
            localStorage.setItem(STORAGE_KEY, JSON.stringify(user));
        } else {
            localStorage.removeItem(STORAGE_KEY);
        }
    }, [user]);

    const contextValue = useMemo<AuthContextValue>(
        () => ({
            user,
            login: setUser,
            logout: () => setUser(null),
            isAdmin: user?.role === "Admin",
        }),
        [user],
    );

    return <AuthContext.Provider value={contextValue}>{children}</AuthContext.Provider>;
};

// eslint-disable-next-line react-refresh/only-export-components
export const useAuth = (): AuthContextValue => {
    const context = useContext(AuthContext);
    if (!context) {
        throw new Error("useAuth must be used within an AuthProvider");
    }
    return context;
};
