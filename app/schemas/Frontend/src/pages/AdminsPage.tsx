import { useState } from "react";
import type { FormEvent } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import {
    createAdmin,
    deleteAdmin,
    fetchAdminLogs,
    fetchAdmins,
} from "../api/admins";
import { PageHeader } from "../components/PageHeader";
import { Card } from "../components/Card";
import { FormField } from "../components/FormField";
import { DataTable } from "../components/DataTable";
import type { Column } from "../components/DataTable";
import { LoadingState } from "../components/LoadingState";
import { ErrorMessage } from "../components/ErrorMessage";
import { getErrorMessage } from "../api/client";
import type { Admin, AdminCreatePayload, AdminLog } from "../types";

const defaultForm: AdminCreatePayload = {
    admin_id: "",
    full_name: "",
    password: "",
};

export const AdminsPage = () => {
    const queryClient = useQueryClient();
    const [form, setForm] = useState<AdminCreatePayload>(defaultForm);
    const [formError, setFormError] = useState<string | null>(null);
    const [deleteTarget, setDeleteTarget] = useState<string | null>(null);

    const adminsQuery = useQuery({ queryKey: ["admins"], queryFn: fetchAdmins });
    const logsQuery = useQuery({ queryKey: ["admin-logs"], queryFn: fetchAdminLogs });

    const createMutation = useMutation({
        mutationFn: createAdmin,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["admins"] });
            queryClient.invalidateQueries({ queryKey: ["admin-logs"] });
            setForm(defaultForm);
            setFormError(null);
        },
        onError: (error) => setFormError(getErrorMessage(error)),
    });

    const deleteMutation = useMutation({
        mutationFn: deleteAdmin,
        onMutate: (adminId: string) => {
            setDeleteTarget(adminId);
        },
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["admins"] });
            queryClient.invalidateQueries({ queryKey: ["admin-logs"] });
            setFormError(null);
        },
        onError: (error) => setFormError(getErrorMessage(error)),
        onSettled: () => setDeleteTarget(null),
    });

    const handleChange = (event: FormEvent<HTMLInputElement>) => {
        const { name, value } = event.currentTarget;
        setForm((previous) => ({ ...previous, [name]: value }));
    };

    const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        setFormError(null);
        createMutation.mutate(form);
    };

    const handleDelete = (adminId: string) => {
        setFormError(null);
        deleteMutation.mutate(adminId);
    };

    const columns: Column<Admin>[] = [
        {
            header: "Admin ID",
            render: (admin) => admin.admin_id,
        },
        {
            header: "Full Name",
            render: (admin) => admin.full_name,
        },
        {
            header: "Actions",
            className: "table__cell--actions",
            render: (admin) => (
                <button
                    type="button"
                    className="button danger"
                    onClick={() => handleDelete(admin.admin_id)}
                    disabled={deleteMutation.isPending && deleteTarget === admin.admin_id}
                >
                    {deleteMutation.isPending && deleteTarget === admin.admin_id ? "Removing…" : "Remove"}
                </button>
            ),
        },
    ];

    const queryError = adminsQuery.error ? getErrorMessage(adminsQuery.error) : null;
    const logsError = logsQuery.error ? getErrorMessage(logsQuery.error) : null;
    const errorMessage = formError ?? queryError ?? logsError;

    return (
        <div>
            <PageHeader
                title="Admin Directory"
                description="Create and manage admin accounts."
            />
            {adminsQuery.isLoading ? <LoadingState /> : null}
            <ErrorMessage message={errorMessage} />
            <div className="dashboard-grid">
                <Card title="Add Admin">
                    <form className="form" onSubmit={handleSubmit}>
                        <FormField label="Admin ID" htmlFor="admin_id">
                            <input
                                id="admin_id"
                                name="admin_id"
                                value={form.admin_id}
                                onChange={handleChange}
                                className="form-control"
                                placeholder="Unique admin identifier"
                                required
                            />
                        </FormField>
                        <FormField label="Full Name" htmlFor="full_name">
                            <input
                                id="full_name"
                                name="full_name"
                                value={form.full_name}
                                onChange={handleChange}
                                className="form-control"
                                placeholder="Admin full name"
                                required
                            />
                        </FormField>
                        <FormField label="Temporary Password" htmlFor="password">
                            <input
                                id="password"
                                name="password"
                                type="password"
                                value={form.password}
                                onChange={handleChange}
                                className="form-control"
                                placeholder="Set a temporary password"
                                required
                            />
                        </FormField>
                        <div className="form-actions">
                            <button type="submit" className="button" disabled={createMutation.isPending}>
                                {createMutation.isPending ? "Creating…" : "Create admin"}
                            </button>
                        </div>
                    </form>
                </Card>
                <Card title="Admin Accounts">
                    {adminsQuery.data ? (
                        <DataTable data={adminsQuery.data} columns={columns} emptyMessage="No admins found." />
                    ) : null}
                </Card>
                {logsQuery.data && logsQuery.data.length > 0 ? (
                    <Card title="Recent Activity">
                        <AdminLogTable logs={logsQuery.data} />
                    </Card>
                ) : null}
            </div>
        </div>
    );
};

const AdminLogTable = ({ logs }: { logs: AdminLog[] }) => {
    const columns: Column<AdminLog>[] = [
        { header: "Log ID", render: (log) => log.log_id },
        { header: "Admin", render: (log) => log.admin_id },
        { header: "Action", render: (log) => log.action_type },
        {
            header: "Timestamp",
            render: (log) => new Date(log.action_time).toLocaleString(),
        },
    ];

    return <DataTable data={logs.slice(0, 10)} columns={columns} emptyMessage="No log entries." />;
};
