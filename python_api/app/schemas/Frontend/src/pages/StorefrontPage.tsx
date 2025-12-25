import { useEffect, useMemo, useState } from "react";
import type { ChangeEvent } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import { fetchProducts, type ProductQueryOptions } from "../api/products";
import { fetchCategories } from "../api/categories";
import { fetchUsers } from "../api/users";
import { createOrder } from "../api/orders";
import { PageHeader } from "../components/PageHeader";
import { LoadingState } from "../components/LoadingState";
import { ErrorMessage } from "../components/ErrorMessage";
import { getErrorMessage } from "../api/client";
import { useAuth } from "../context/AuthContext";
import type { AppUser, Category, Product } from "../types";

const PRODUCT_QUERY: ProductQueryOptions = {
    isActive: true,
    limit: 120,
};

interface CartItem {
    product: Product;
    quantity: number;
}

export const StorefrontPage = () => {
    const queryClient = useQueryClient();
    const [searchTerm, setSearchTerm] = useState("");
    const [selectedCategory, setSelectedCategory] = useState<number | "all">("all");
    const [cartItems, setCartItems] = useState<CartItem[]>([]);
    const [paymentMethod, setPaymentMethod] = useState("Credit Card");
    const [selectedUserId, setSelectedUserId] = useState<number | null>(null);
    const [checkoutMessage, setCheckoutMessage] = useState<string | null>(null);
    const [checkoutError, setCheckoutError] = useState<string | null>(null);

    const { user, isAdmin } = useAuth();

    const productsQuery = useQuery({
        queryKey: ["storefront-products"],
        queryFn: () => fetchProducts(PRODUCT_QUERY),
        staleTime: 60_000,
    });

    const categoriesQuery = useQuery({
        queryKey: ["storefront-categories"],
        queryFn: fetchCategories,
        staleTime: 60_000,
    });

    const usersQuery = useQuery({
        queryKey: ["storefront-users"],
        queryFn: fetchUsers,
        enabled: isAdmin || (!user?.user_id && Boolean(user?.username)),
    });

    useEffect(() => {
        if (!isAdmin) {
            if (user?.user_id) {
                setSelectedUserId(user.user_id);
                return;
            }
            if (usersQuery.data && user?.username) {
                const match = usersQuery.data.find(
                    (candidate) => candidate.user_name === user.username,
                );
                if (match) {
                    setSelectedUserId(match.user_id);
                }
            }
            return;
        }
        const data = usersQuery.data ?? [];
        if (!data.length) {
            return;
        }
        if (selectedUserId !== null && data.some((candidate) => candidate.user_id === selectedUserId)) {
            return;
        }
        if (user) {
            const match = data.find((candidate) => candidate.user_name === user.username);
            if (match) {
                setSelectedUserId(match.user_id);
                return;
            }
        }
        setSelectedUserId(data[0].user_id);
    }, [isAdmin, user, usersQuery.data, selectedUserId]);

    const handleSearchChange = (event: ChangeEvent<HTMLInputElement>) => {
        setSearchTerm(event.currentTarget.value);
    };

    const handleCategoryChange = (event: ChangeEvent<HTMLSelectElement>) => {
        const value = event.currentTarget.value;
        setSelectedCategory(value === "all" ? "all" : Number(value));
    };

    const products = productsQuery.data ?? [];
    const categories: Category[] = categoriesQuery.data ?? [];
    const selectableUsers: Array<Pick<AppUser, "user_id" | "user_name">> = isAdmin
        ? usersQuery.data ?? []
        : user?.user_id
            ? [{ user_id: user.user_id, user_name: user.username }]
            : usersQuery.data && user?.username
                ? usersQuery.data
                      .filter((candidate) => candidate.user_name === user.username)
                      .map((item) => ({ user_id: item.user_id, user_name: item.user_name }))
                : [];

    const handleAddToCart = (product: Product) => {
        setCheckoutMessage(null);
        setCheckoutError(null);
        setCartItems((previous) => {
            const current = previous.find((item) => item.product.prod_id === product.prod_id);
            if (current) {
                if (current.quantity >= product.prod_qty) {
                    return previous;
                }
                return previous.map((item) =>
                    item.product.prod_id === product.prod_id
                        ? { ...item, quantity: item.quantity + 1 }
                        : item,
                );
            }
            return [...previous, { product, quantity: 1 }];
        });
    };

    const handleQuantityChange = (productId: number, delta: number) => {
        setCartItems((previous) =>
            previous
                .map((item) => {
                    if (item.product.prod_id !== productId) {
                        return item;
                    }
                    const updated = Math.min(
                        Math.max(item.quantity + delta, 0),
                        item.product.prod_qty,
                    );
                    return { ...item, quantity: updated };
                })
                .filter((item) => item.quantity > 0),
        );
    };

    const handleRemoveFromCart = (productId: number) => {
        setCartItems((previous) => previous.filter((item) => item.product.prod_id !== productId));
    };

    const cartTotal = cartItems.reduce((total, item) => total + item.product.prod_price * item.quantity, 0);
    const totalQuantity = cartItems.reduce((total, item) => total + item.quantity, 0);

    const orderMutation = useMutation({
        mutationFn: createOrder,
        onSuccess: (order) => {
            setCheckoutMessage(`Order #${order.order_id} processed successfully.`);
            setCheckoutError(null);
            setCartItems([]);
            queryClient.invalidateQueries({ queryKey: ["storefront-products"] });
        },
        onError: (error) => {
            setCheckoutError(getErrorMessage(error));
            setCheckoutMessage(null);
        },
    });

    const handleCheckout = () => {
        if (!selectedUserId) {
            setCheckoutError("Select an account to place the order.");
            setCheckoutMessage(null);
            return;
        }
        if (!cartItems.length) {
            setCheckoutError("Add items to the cart before processing payment.");
            setCheckoutMessage(null);
            return;
        }
        const items = cartItems.map((item) => ({
            product_id: item.product.prod_id,
            quantity: item.quantity,
        }));
        orderMutation.mutate({
            user_id: selectedUserId,
            payment_method: paymentMethod,
            items,
        });
    };

    const filteredProducts = useMemo(() => {
        const term = searchTerm.trim().toLowerCase();
        return products
            .filter((product) => (selectedCategory === "all" ? true : product.prod_cat_id === selectedCategory))
            .filter((product) => (term ? product.prod_name.toLowerCase().includes(term) || (product.description ?? "").toLowerCase().includes(term) : true))
            .sort((a, b) => Number(b.is_featured) - Number(a.is_featured) || a.prod_name.localeCompare(b.prod_name));
    }, [products, searchTerm, selectedCategory]);

    const error =
        productsQuery.error ||
        categoriesQuery.error ||
        (usersQuery.isError ? usersQuery.error : null);
    const errorMessage = error ? getErrorMessage(error) : null;

    const isLoading =
        productsQuery.isLoading ||
        categoriesQuery.isLoading ||
        usersQuery.isLoading;

    return (
        <div>
            <PageHeader
                title="Storefront"
                description="Browse the latest games, featured releases, and digital currency bundles."
            />
            {isLoading ? <LoadingState /> : null}
            <ErrorMessage message={errorMessage} />
            <div className="storefront-controls">
                <input
                    type="search"
                    className="form-control storefront-search"
                    placeholder="Search titles or descriptions"
                    value={searchTerm}
                    onChange={handleSearchChange}
                    aria-label="Search products"
                />
                <select
                    className="form-control storefront-category"
                    value={selectedCategory === "all" ? "all" : selectedCategory}
                    onChange={handleCategoryChange}
                    aria-label="Filter by category"
                >
                    <option value="all">All categories</option>
                    {categories.map((category) => (
                        <option key={category.cat_id} value={category.cat_id}>
                            {category.category_name}
                        </option>
                    ))}
                </select>
            </div>
            <section className="storefront-grid">
                {filteredProducts.length ? (
                    filteredProducts.map((product) => (
                        <StorefrontCard
                            key={product.prod_id}
                            product={product}
                            onAddToCart={handleAddToCart}
                            isAtCapacity={
                                cartItems.find((item) => item.product.prod_id === product.prod_id)?.quantity ===
                                product.prod_qty
                            }
                        />
                    ))
                ) : (
                    <div className="storefront-empty">No products match your filters right now.</div>
                )}
            </section>
            <section className="storefront-cart">
                <header className="storefront-cart__header">
                    <h2>Shopping Cart</h2>
                    <span>{totalQuantity} items</span>
                </header>
                {cartItems.length ? (
                    <table className="table storefront-cart__table">
                        <thead>
                            <tr>
                                <th scope="col">Product</th>
                                <th scope="col">Qty</th>
                                <th scope="col">Unit price</th>
                                <th scope="col">Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            {cartItems.map((item) => (
                                <tr key={item.product.prod_id}>
                                    <td>{item.product.prod_name}</td>
                                    <td>
                                        <div className="storefront-cart__quantity">
                                            <button
                                                type="button"
                                                className="button secondary"
                                                onClick={() => handleQuantityChange(item.product.prod_id, -1)}
                                            >
                                                -
                                            </button>
                                            <span>{item.quantity}</span>
                                            <button
                                                type="button"
                                                className="button secondary"
                                                onClick={() => handleQuantityChange(item.product.prod_id, 1)}
                                                disabled={item.quantity >= item.product.prod_qty}
                                            >
                                                +
                                            </button>
                                        </div>
                                    </td>
                                    <td>${item.product.prod_price.toFixed(2)}</td>
                                    <td>
                                        <button
                                            type="button"
                                            className="button danger"
                                            onClick={() => handleRemoveFromCart(item.product.prod_id)}
                                        >
                                            Remove
                                        </button>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                ) : (
                    <p className="muted">Add games to start building your order.</p>
                )}
                <div className="storefront-cart__checkout">
                    <div>
                        <label className="form-field__label" htmlFor="cart-user">
                            Account
                        </label>
                        <select
                            id="cart-user"
                            className="form-control"
                            value={selectedUserId ?? ""}
                            onChange={(event) => setSelectedUserId(Number(event.currentTarget.value))}
                            disabled={!selectableUsers.length}
                        >
                            {selectableUsers.map((item) => (
                                <option key={item.user_id} value={item.user_id}>
                                    {item.user_name}
                                </option>
                            ))}
                        </select>
                    </div>
                    <div>
                        <label className="form-field__label" htmlFor="cart-payment">
                            Payment method
                        </label>
                        <select
                            id="cart-payment"
                            className="form-control"
                            value={paymentMethod}
                            onChange={(event) => setPaymentMethod(event.currentTarget.value)}
                        >
                            <option value="Credit Card">Credit Card</option>
                            <option value="Wallet Tokens">Wallet Tokens</option>
                            <option value="Gift Code">Gift Code</option>
                        </select>
                    </div>
                    <div className="storefront-cart__total">
                        <span>Total</span>
                        <strong>${cartTotal.toFixed(2)}</strong>
                    </div>
                    <button
                        type="button"
                        className="button"
                        onClick={handleCheckout}
                        disabled={orderMutation.isPending || !cartItems.length}
                    >
                        {orderMutation.isPending ? "Processing…" : "Process payment"}
                    </button>
                </div>
                {checkoutMessage ? <div className="alert success">{checkoutMessage}</div> : null}
                {checkoutError ? <div className="alert danger">{checkoutError}</div> : null}
            </section>
        </div>
    );
};

const StorefrontCard = ({
    product,
    onAddToCart,
    isAtCapacity,
}: {
    product: Product;
    onAddToCart: (product: Product) => void;
    isAtCapacity: boolean;
}) => {
    const description = product.description ?? "Product description will be available soon.";
    const outOfStock = product.prod_qty === 0;
    const disabled = outOfStock || isAtCapacity;
    return (
        <article className="storefront-card">
            {product.banner_url ? (
                <img src={product.banner_url} alt={product.prod_name} className="storefront-card__banner" loading="lazy" />
            ) : (
                <div className="storefront-card__banner storefront-card__banner--placeholder">Image coming soon</div>
            )}
            <div className="storefront-card__body">
                <header className="storefront-card__header">
                    <h3>{product.prod_name}</h3>
                    {product.is_featured ? <span className="storefront-tag">Featured</span> : null}
                </header>
                <p className="storefront-card__description">{description}</p>
                <dl className="storefront-card__meta">
                    <div>
                        <dt>Platform</dt>
                        <dd>{product.platform ?? "Multi-platform"}</dd>
                    </div>
                    <div>
                        <dt>Availability</dt>
                        <dd>{product.prod_qty > 0 ? `${product.prod_qty} in stock` : "Out of stock"}</dd>
                    </div>
                    {product.token_price ? (
                        <div>
                            <dt>Token Value</dt>
                            <dd>{product.token_price} pts</dd>
                        </div>
                    ) : null}
                </dl>
                <footer className="storefront-card__footer">
                    <span className="storefront-card__price">${product.prod_price.toFixed(2)}</span>
                    <button
                        className="button"
                        type="button"
                        onClick={() => onAddToCart(product)}
                        disabled={disabled}
                    >
                        {outOfStock ? "Out of stock" : isAtCapacity ? "Max added" : "Add to cart"}
                    </button>
                </footer>
            </div>
        </article>
    );
};
