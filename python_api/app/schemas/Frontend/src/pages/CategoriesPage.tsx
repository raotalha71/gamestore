import { useState } from "react";
import type { FormEvent } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import {
    createCategory,
    deleteCategory,
    fetchCategories,
    fetchCategoryLogs,
} from "../api/categories";
import { PageHeader } from "../components/PageHeader";
import { Card } from "../components/Card";
import { FormField } from "../components/FormField";
import { DataTable } from "../components/DataTable";
import type { Column } from "../components/DataTable";
import { LoadingState } from "../components/LoadingState";
import { ErrorMessage } from "../components/ErrorMessage";
import { getErrorMessage } from "../api/client";
import type { Category, CategoryCreatePayload, CategoryLog } from "../types";

const defaultForm: CategoryCreatePayload = {
    category_name: "",
    category_desc: "",
};

export const CategoriesPage = () => {
    const queryClient = useQueryClient();
    const [form, setForm] = useState<CategoryCreatePayload>(defaultForm);
    const [formError, setFormError] = useState<string | null>(null);
    const [deleteTarget, setDeleteTarget] = useState<number | null>(null);

    const categoriesQuery = useQuery({ queryKey: ["categories"], queryFn: fetchCategories });
    const logsQuery = useQuery({ queryKey: ["category-logs"], queryFn: fetchCategoryLogs });

    const createMutation = useMutation({
        mutationFn: createCategory,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["categories"] });
            queryClient.invalidateQueries({ queryKey: ["category-logs"] });
            setForm(defaultForm);
            setFormError(null);
        },
        onError: (error) => setFormError(getErrorMessage(error)),
    });

    const deleteMutation = useMutation({
        mutationFn: deleteCategory,
        onMutate: (catId: number) => setDeleteTarget(catId),
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["categories"] });
            queryClient.invalidateQueries({ queryKey: ["category-logs"] });
            setFormError(null);
        },
        onError: (error) => setFormError(getErrorMessage(error)),
        onSettled: () => setDeleteTarget(null),
    });

    const handleChange = (event: FormEvent<HTMLInputElement | HTMLTextAreaElement>) => {
        const { name, value } = event.currentTarget;
        setForm((previous) => ({ ...previous, [name]: value }));
    };

    const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        setFormError(null);
        createMutation.mutate(form);
    };

    const handleDelete = (catId: number) => {
        setFormError(null);
        deleteMutation.mutate(catId);
    };

    const columns: Column<Category>[] = [
        {
            header: "Category ID",
            render: (category) => category.cat_id,
        },
        {
            header: "Name",
            render: (category) => category.category_name,
        },
        {
            header: "Description",
            render: (category) => category.category_desc,
        },
        {
            header: "Actions",
            className: "table__cell--actions",
            render: (category) => (
                <button
                    type="button"
                    className="button danger"
                    onClick={() => handleDelete(category.cat_id)}
                    disabled={deleteMutation.isPending && deleteTarget === category.cat_id}
                >
                    {deleteMutation.isPending && deleteTarget === category.cat_id ? "Removing…" : "Remove"}
                </button>
            ),
        },
    ];

    const queryError = categoriesQuery.error ? getErrorMessage(categoriesQuery.error) : null;
    const logsError = logsQuery.error ? getErrorMessage(logsQuery.error) : null;
    const errorMessage = formError ?? queryError ?? logsError;

    return (
        <div>
            <PageHeader
                title="Product Categories"
                description="Group products under descriptive categories."
            />
            {categoriesQuery.isLoading ? <LoadingState /> : null}
            <ErrorMessage message={errorMessage} />
            <div className="dashboard-grid">
                <Card title="Add Category">
                    <form className="form" onSubmit={handleSubmit}>
                        <FormField label="Name" htmlFor="category_name">
                            <input
                                id="category_name"
                                name="category_name"
                                value={form.category_name}
                                onChange={handleChange}
                                className="form-control"
                                placeholder="Category name"
                                required
                            />
                        </FormField>
                        <FormField label="Description" htmlFor="category_desc">
                            <textarea
                                id="category_desc"
                                name="category_desc"
                                value={form.category_desc}
                                onChange={handleChange}
                                className="form-control"
                                placeholder="Describe the category"
                                rows={3}
                                required
                            />
                        </FormField>
                        <div className="form-actions">
                            <button type="submit" className="button" disabled={createMutation.isPending}>
                                {createMutation.isPending ? "Creating…" : "Create category"}
                            </button>
                        </div>
                    </form>
                </Card>
                <Card title="Categories">
                    {categoriesQuery.data ? (
                        <DataTable data={categoriesQuery.data} columns={columns} emptyMessage="No categories found." />
                    ) : null}
                </Card>
                {logsQuery.data && logsQuery.data.length > 0 ? (
                    <Card title="Recent Activity">
                        <CategoryLogTable logs={logsQuery.data} />
                    </Card>
                ) : null}
            </div>
        </div>
    );
};

const CategoryLogTable = ({ logs }: { logs: CategoryLog[] }) => {
    const columns: Column<CategoryLog>[] = [
        { header: "Log ID", render: (log) => log.log_id },
        { header: "Category", render: (log) => log.category_name },
        { header: "Action", render: (log) => log.action_type },
        {
            header: "Timestamp",
            render: (log) => new Date(log.action_time).toLocaleString(),
        },
    ];

    return <DataTable data={logs.slice(0, 10)} columns={columns} emptyMessage="No log entries." />;
};
