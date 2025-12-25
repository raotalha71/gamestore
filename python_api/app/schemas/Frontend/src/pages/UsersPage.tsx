import { useState } from "react";
import type { FormEvent } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import { createUser, deleteUser, fetchUserLogs, fetchUsers } from "../api/users";
import { PageHeader } from "../components/PageHeader";
import { Card } from "../components/Card";
import { FormField } from "../components/FormField";
import { DataTable } from "../components/DataTable";
import type { Column } from "../components/DataTable";
import { LoadingState } from "../components/LoadingState";
import { ErrorMessage } from "../components/ErrorMessage";
import { getErrorMessage } from "../api/client";
import type { AppUser, UserCreatePayload, UserLog } from "../types";

const defaultForm: UserCreatePayload = {
    user_name: "",
    user_age: 18,
    user_phone: "",
    user_pass: "",
};

export const UsersPage = () => {
    const queryClient = useQueryClient();
    const [form, setForm] = useState<UserCreatePayload>(defaultForm);
    const [formError, setFormError] = useState<string | null>(null);
    const [deleteTarget, setDeleteTarget] = useState<number | null>(null);

    const usersQuery = useQuery({ queryKey: ["users"], queryFn: fetchUsers });
    const logsQuery = useQuery({ queryKey: ["user-logs"], queryFn: fetchUserLogs });

    const createMutation = useMutation({
        mutationFn: createUser,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["users"] });
            queryClient.invalidateQueries({ queryKey: ["user-logs"] });
            setForm(defaultForm);
            setFormError(null);
        },
        onError: (error) => setFormError(getErrorMessage(error)),
    });

    const deleteMutation = useMutation({
        mutationFn: deleteUser,
        onMutate: (userId: number) => setDeleteTarget(userId),
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["users"] });
            queryClient.invalidateQueries({ queryKey: ["user-logs"] });
            setFormError(null);
        },
        onError: (error) => setFormError(getErrorMessage(error)),
        onSettled: () => setDeleteTarget(null),
    });

    const handleChange = (event: FormEvent<HTMLInputElement>) => {
        const { name, value } = event.currentTarget;
        setForm((previous) => ({
            ...previous,
            [name]: name === "user_age" ? Number(value) : value,
        }));
    };

    const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        setFormError(null);
        createMutation.mutate(form);
    };

    const handleDelete = (userId: number) => {
        setFormError(null);
        deleteMutation.mutate(userId);
    };

    const columns: Column<AppUser>[] = [
        {
            header: "User ID",
            render: (user) => user.user_id,
        },
        {
            header: "Name",
            render: (user) => user.user_name,
        },
        {
            header: "Age",
            render: (user) => user.user_age,
        },
        {
            header: "Phone",
            render: (user) => user.user_phone,
        },
        {
            header: "Actions",
            className: "table__cell--actions",
            render: (user) => (
                <button
                    type="button"
                    className="button danger"
                    onClick={() => handleDelete(user.user_id)}
                    disabled={deleteMutation.isPending && deleteTarget === user.user_id}
                >
                    {deleteMutation.isPending && deleteTarget === user.user_id ? "Removing…" : "Remove"}
                </button>
            ),
        },
    ];

    const queryError = usersQuery.error ? getErrorMessage(usersQuery.error) : null;
    const logsError = logsQuery.error ? getErrorMessage(logsQuery.error) : null;
    const errorMessage = formError ?? queryError ?? logsError;

    return (
        <div>
            <PageHeader
                title="Customers"
                description="Maintain the list of registered store customers."
            />
            {usersQuery.isLoading ? <LoadingState /> : null}
            <ErrorMessage message={errorMessage} />
            <div className="dashboard-grid">
                <Card title="Add Customer">
                    <form className="form" onSubmit={handleSubmit}>
                        <FormField label="Full name" htmlFor="user_name">
                            <input
                                id="user_name"
                                name="user_name"
                                value={form.user_name}
                                onChange={handleChange}
                                className="form-control"
                                placeholder="Customer full name"
                                required
                            />
                        </FormField>
                        <FormField label="Age" htmlFor="user_age">
                            <input
                                id="user_age"
                                name="user_age"
                                type="number"
                                min={0}
                                value={form.user_age}
                                onChange={handleChange}
                                className="form-control"
                                required
                            />
                        </FormField>
                        <FormField label="Phone" htmlFor="user_phone">
                            <input
                                id="user_phone"
                                name="user_phone"
                                value={form.user_phone}
                                onChange={handleChange}
                                className="form-control"
                                placeholder="Contact number"
                                required
                            />
                        </FormField>
                        <FormField label="Temporary password" htmlFor="user_pass">
                            <input
                                id="user_pass"
                                name="user_pass"
                                type="password"
                                value={form.user_pass}
                                onChange={handleChange}
                                className="form-control"
                                placeholder="Temporary password"
                                required
                            />
                        </FormField>
                        <div className="form-actions">
                            <button type="submit" className="button" disabled={createMutation.isPending}>
                                {createMutation.isPending ? "Creating…" : "Create customer"}
                            </button>
                        </div>
                    </form>
                </Card>
                <Card title="Customer List">
                    {usersQuery.data ? (
                        <DataTable data={usersQuery.data} columns={columns} emptyMessage="No customers found." />
                    ) : null}
                </Card>
                {logsQuery.data && logsQuery.data.length > 0 ? (
                    <Card title="Recent Activity">
                        <UserLogTable logs={logsQuery.data} />
                    </Card>
                ) : null}
            </div>
        </div>
    );
};

const UserLogTable = ({ logs }: { logs: UserLog[] }) => {
    const columns: Column<UserLog>[] = [
        { header: "Log ID", render: (log) => log.log_id },
        {
            header: "Name",
            render: (log) => log.user_name,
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

    return <DataTable data={logs.slice(0, 10)} columns={columns} emptyMessage="No log entries." />;
};
