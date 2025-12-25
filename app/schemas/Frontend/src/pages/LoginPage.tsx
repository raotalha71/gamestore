import { useState } from "react";
import type { FormEvent } from "react";
import { useMutation } from "@tanstack/react-query";
import { useNavigate } from "react-router-dom";

import { login } from "../api/auth";
import { ErrorMessage } from "../components/ErrorMessage";
import { FormField } from "../components/FormField";
import { Card } from "../components/Card";
import { useAuth } from "../context/AuthContext";
import { getErrorMessage } from "../api/client";
import type { LoginPayload } from "../types";

const defaultForm: LoginPayload = {
    username: "",
    password: "",
    role: "Admin",
};

export const LoginPage = () => {
    const { login: setAuth } = useAuth();
    const navigate = useNavigate();
    const [form, setForm] = useState<LoginPayload>(defaultForm);
    const [error, setError] = useState<string | null>(null);

    const mutation = useMutation({
        mutationFn: login,
        onSuccess: (data) => {
            setAuth(data);
            navigate("/", { replace: true });
        },
        onError: (err) => {
            setError(getErrorMessage(err));
        },
    });

    const handleChange = (event: FormEvent<HTMLInputElement | HTMLSelectElement>) => {
        const target = event.currentTarget;
        const name = target.name as keyof LoginPayload;
        const value = target.value;
        setForm((previous) => ({ ...previous, [name]: value }));
    };

    const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        setError(null);
        mutation.mutate(form);
    };

    return (
        <div className="login-page">
            <Card title="Sign in">
                <form className="form" onSubmit={handleSubmit}>
                    <ErrorMessage message={error} />
                    <FormField label="Role" htmlFor="role">
                        <select
                            id="role"
                            name="role"
                            value={form.role}
                            onChange={handleChange}
                            className="form-control"
                        >
                            <option value="Admin">Admin</option>
                            <option value="User">User</option>
                        </select>
                    </FormField>
                    <FormField label="Username" htmlFor="username">
                        <input
                            id="username"
                            name="username"
                            value={form.username}
                            onChange={handleChange}
                            className="form-control"
                            placeholder="Enter username"
                            required
                        />
                    </FormField>
                    <FormField label="Password" htmlFor="password">
                        <input
                            id="password"
                            name="password"
                            type="password"
                            value={form.password}
                            onChange={handleChange}
                            className="form-control"
                            placeholder="Enter password"
                            required
                        />
                    </FormField>
                    <div className="form-actions">
                        <button type="submit" className="button" disabled={mutation.isPending}>
                            {mutation.isPending ? "Signing in…" : "Sign in"}
                        </button>
                    </div>
                </form>
            </Card>
        </div>
    );
};
