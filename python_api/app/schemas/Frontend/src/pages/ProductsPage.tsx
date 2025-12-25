import { ChangeEvent, FormEvent, useMemo, useState } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import {
    createProduct,
    deleteProduct,
    fetchProductLogs,
    fetchProducts,
} from "../api/products";
import { fetchCategories } from "../api/categories";
import { PageHeader } from "../components/PageHeader";
import { Card } from "../components/Card";
import { FormField } from "../components/FormField";
import { DataTable } from "../components/DataTable";
import type { Column } from "../components/DataTable";
import { LoadingState } from "../components/LoadingState";
import { ErrorMessage } from "../components/ErrorMessage";
import { getErrorMessage } from "../api/client";
import type { Product, ProductCreatePayload, ProductLog } from "../types";

interface ProductFormState {
    prod_name: string;
    prod_cat_id: number;
    prod_price: string;
    prod_qty: string;
    description: string;
    banner_url: string;
    platform: string;
    token_price: string;
    is_featured: boolean;
    is_active: boolean;
}

const defaultForm: ProductFormState = {
    prod_name: "",
    prod_cat_id: 0,
    prod_price: "0",
    prod_qty: "0",
    description: "",
    banner_url: "",
    platform: "",
    token_price: "",
    is_featured: false,
    is_active: true,
};

export const ProductsPage = () => {
    const queryClient = useQueryClient();
    const [form, setForm] = useState<ProductFormState>(defaultForm);
    const [formError, setFormError] = useState<string | null>(null);
    const [deleteTarget, setDeleteTarget] = useState<number | null>(null);

    const productsQuery = useQuery({ queryKey: ["products"], queryFn: () => fetchProducts() });
    const categoriesQuery = useQuery({ queryKey: ["categories"], queryFn: fetchCategories });
    const logsQuery = useQuery({ queryKey: ["product-logs"], queryFn: fetchProductLogs });

    const categoryOptions = categoriesQuery.data ?? [];

    const createMutation = useMutation({
        mutationFn: createProduct,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["products"] });
            queryClient.invalidateQueries({ queryKey: ["product-logs"] });
            setForm((previous) => ({
                ...defaultForm,
                prod_cat_id: previous.prod_cat_id,
            }));
            setFormError(null);
        },
        onError: (error) => setFormError(getErrorMessage(error)),
    });

    const deleteMutation = useMutation({
        mutationFn: deleteProduct,
        onMutate: (prodId: number) => setDeleteTarget(prodId),
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["products"] });
            queryClient.invalidateQueries({ queryKey: ["product-logs"] });
            setFormError(null);
        },
        onError: (error) => setFormError(getErrorMessage(error)),
        onSettled: () => setDeleteTarget(null),
    });

    const selectedCategoryId = form.prod_cat_id || categoryOptions[0]?.cat_id || 0;

    const handleSelectChange = (event: ChangeEvent<HTMLSelectElement>) => {
        const { value } = event.currentTarget;
        setForm((previous) => ({
            ...previous,
            prod_cat_id: Number(value),
        }));
    };

    const handleInputChange = (event: ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
        const target = event.currentTarget;
        const { name, value } = target;
        if (target instanceof HTMLInputElement && target.type === "checkbox") {
            setForm((previous) => ({
                ...previous,
                [name]: target.checked,
            }));
            return;
        }
        setForm((previous) => ({
            ...previous,
            [name]: value,
        }));
    };

    const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        setFormError(null);

        const payload: ProductCreatePayload = {
            prod_name: form.prod_name.trim(),
            prod_cat_id: selectedCategoryId,
            prod_price: Number(form.prod_price || 0),
            prod_qty: Number(form.prod_qty || 0),
            description: form.description.trim() || undefined,
            banner_url: form.banner_url.trim() || undefined,
            platform: form.platform.trim() || undefined,
            token_price: form.token_price ? Number(form.token_price) : undefined,
            is_featured: form.is_featured,
            is_active: form.is_active,
        };

        if (!payload.prod_name) {
            setFormError("Product name is required.");
            return;
        }

        if (!payload.prod_cat_id) {
            setFormError("Add a category before creating products.");
            return;
        }

        if (Number.isNaN(payload.prod_price) || Number.isNaN(payload.prod_qty)) {
            setFormError("Enter valid numeric values for price and quantity.");
            return;
        }

        createMutation.mutate(payload);
    };

    const handleDelete = (prodId: number) => {
        setFormError(null);
        deleteMutation.mutate(prodId);
    };

    const products = useMemo(() => productsQuery.data ?? [], [productsQuery.data]);

    const columns: Column<Product>[] = [
        {
            header: "Banner",
            render: (product) =>
                product.banner_url ? (
                    <img
                        src={product.banner_url}
                        alt={product.prod_name}
                        className="product-banner"
                    />
                ) : (
                    <span className="muted">No banner</span>
                ),
        },
        { header: "Name", render: (product) => product.prod_name },
        {
            header: "Category",
            render: (product) => product.category_name ?? product.prod_cat_id,
        },
        {
            header: "Platform",
            render: (product) => product.platform ?? "-",
        },
        {
            header: "Description",
            render: (product) => {
                if (!product.description) {
                    return "-";
                }
                return product.description.length > 70
                    ? `${product.description.slice(0, 67)}…`
                    : product.description;
            },
        },
        {
            header: "Price",
            render: (product) => `$${product.prod_price.toFixed(2)}`,
        },
        {
            header: "Tokens",
            render: (product) => (product.token_price ? `${product.token_price} pts` : "-"),
        },
        {
            header: "Stock",
            render: (product) => product.prod_qty,
        },
        {
            header: "Status",
            render: (product) => (
                <span
                    className="pill"
                    style={{
                        backgroundColor: product.is_active ? "#dcfce7" : "#fee2e2",
                        color: product.is_active ? "#166534" : "#991b1b",
                    }}
                >
                    {product.is_active ? "Active" : "Inactive"}
                </span>
            ),
        },
        {
            header: "Featured",
            render: (product) => (product.is_featured ? "Yes" : "No"),
        },
        {
            header: "Actions",
            className: "table__cell--actions",
            render: (product) => (
                <button
                    type="button"
                    className="button danger"
                    onClick={() => handleDelete(product.prod_id)}
                    disabled={deleteMutation.isPending && deleteTarget === product.prod_id}
                >
                    {deleteMutation.isPending && deleteTarget === product.prod_id ? "Removing…" : "Remove"}
                </button>
            ),
        },
    ];

    const queryError = productsQuery.error ? getErrorMessage(productsQuery.error) : null;
    const categoriesError = categoriesQuery.error ? getErrorMessage(categoriesQuery.error) : null;
    const logsError = logsQuery.error ? getErrorMessage(logsQuery.error) : null;
    const errorMessage = formError ?? queryError ?? categoriesError ?? logsError;

    return (
        <div>
            <PageHeader
                title="Game Catalog"
                description="Manage storefront offerings, marketing banners, and availability."
            />
            {productsQuery.isLoading || categoriesQuery.isLoading ? <LoadingState /> : null}
            <ErrorMessage message={errorMessage} />
            <div className="dashboard-grid">
                <Card title="Add Game or Token">
                    <form className="form" onSubmit={handleSubmit}>
                        <FormField label="Name" htmlFor="prod_name">
                            <input
                                id="prod_name"
                                name="prod_name"
                                value={form.prod_name}
                                onChange={handleInputChange}
                                className="form-control"
                                placeholder="Game title or token bundle"
                                required
                            />
                        </FormField>
                        <FormField label="Category" htmlFor="prod_cat_id">
                            <select
                                id="prod_cat_id"
                                name="prod_cat_id"
                                value={selectedCategoryId}
                                onChange={handleSelectChange}
                                className="form-control"
                                required
                            >
                                {categoryOptions.map((category) => (
                                    <option key={category.cat_id} value={category.cat_id}>
                                        {category.category_name}
                                    </option>
                                ))}
                            </select>
                        </FormField>
                        <FormField label="Platform" htmlFor="platform">
                            <input
                                id="platform"
                                name="platform"
                                value={form.platform}
                                onChange={handleInputChange}
                                className="form-control"
                                placeholder="e.g. PC, PlayStation, Android"
                            />
                        </FormField>
                        <FormField label="Banner URL" htmlFor="banner_url" hint="Paste a promotional image link.">
                                                    <FormField label="Highlights" htmlFor="description" hint="Short marketing description shown to users.">
                                                        <textarea
                                                            id="description"
                                                            name="description"
                                                            value={form.description}
                                                            onChange={handleInputChange}
                                                            className="form-control"
                                                            placeholder="Immersive open-world RPG with branching storylines."
                                                            rows={3}
                                                            maxLength={255}
                                                        />
                                                    </FormField>
                            <input
                                id="banner_url"
                                name="banner_url"
                                value={form.banner_url}
                                onChange={handleInputChange}
                                className="form-control"
                                placeholder="https://…"
                            />
                        </FormField>
                        <FormField label="Price" htmlFor="prod_price">
                            <input
                                id="prod_price"
                                name="prod_price"
                                type="number"
                                min={0}
                                step="0.01"
                                value={form.prod_price}
                                onChange={handleInputChange}
                                className="form-control"
                                required
                            />
                        </FormField>
                        <FormField label="Token Value" htmlFor="token_price" hint="Optional market token price.">
                            <input
                                id="token_price"
                                name="token_price"
                                type="number"
                                min={0}
                                step="1"
                                value={form.token_price}
                                onChange={handleInputChange}
                                className="form-control"
                            />
                        </FormField>
                        <FormField label="Inventory" htmlFor="prod_qty">
                            <input
                                id="prod_qty"
                                name="prod_qty"
                                type="number"
                                min={0}
                                value={form.prod_qty}
                                onChange={handleInputChange}
                                className="form-control"
                                required
                            />
                        </FormField>
                        <div className="form-field">
                            <label className="form-field__label" htmlFor="is_featured">
                                <input
                                    id="is_featured"
                                    name="is_featured"
                                    type="checkbox"
                                    checked={form.is_featured}
                                    onChange={handleInputChange}
                                />
                                <span style={{ marginLeft: 8 }}>Mark as featured on storefront</span>
                            </label>
                        </div>
                        <div className="form-field">
                            <label className="form-field__label" htmlFor="is_active">
                                <input
                                    id="is_active"
                                    name="is_active"
                                    type="checkbox"
                                    checked={form.is_active}
                                    onChange={handleInputChange}
                                />
                                <span style={{ marginLeft: 8 }}>Available for sale</span>
                            </label>
                        </div>
                        <div className="form-actions">
                            <button
                                type="submit"
                                className="button"
                                disabled={createMutation.isPending || !categoryOptions.length}
                            >
                                {createMutation.isPending ? "Creating…" : "Create listing"}
                            </button>
                        </div>
                    </form>
                </Card>
                <Card title="Catalog Inventory">
                    {products.length ? (
                        <DataTable data={products} columns={columns} emptyMessage="No products found." />
                    ) : (
                        <div className="muted">Add a product to populate the catalog.</div>
                    )}
                </Card>
                {logsQuery.data && logsQuery.data.length > 0 ? (
                    <Card title="Recent Activity">
                        <ProductLogTable logs={logsQuery.data} />
                    </Card>
                ) : null}
            </div>
        </div>
    );
};

const ProductLogTable = ({ logs }: { logs: ProductLog[] }) => {
    const columns: Column<ProductLog>[] = [
        { header: "Log ID", render: (log) => log.log_id },
        { header: "Product", render: (log) => log.prod_name },
        { header: "Action", render: (log) => log.action_type },
        {
            header: "Price",
            render: (log) => `$${log.prod_price.toFixed(2)}`,
        },
        {
            header: "Timestamp",
            render: (log) => new Date(log.action_time).toLocaleString(),
        },
    ];

    return <DataTable data={logs.slice(0, 10)} columns={columns} emptyMessage="No log entries." />;
};
