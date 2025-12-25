export type UserRole = "Admin" | "User";

export interface LoginPayload {
    role: UserRole;
    username: string;
    password: string;
}

export interface LoginResponse {
    username: string;
    role: UserRole;
    full_name?: string | null;
    user_id?: number | null;
}

export interface Admin {
    admin_id: string;
    full_name: string;
}

export interface AdminCreatePayload {
    admin_id: string;
    full_name: string;
    password: string;
}

export interface AdminUpdatePayload {
    full_name?: string;
    password?: string;
}

export interface AdminLog {
    log_id: number;
    admin_id: string;
    action_type: string;
    action_time: string;
    full_name: string;
    password: string;
    old_full_name?: string | null;
    old_password?: string | null;
}

export interface Category {
    cat_id: number;
    category_name: string;
    category_desc: string;
}

export interface CategoryCreatePayload {
    category_name: string;
    category_desc: string;
}

export interface CategoryUpdatePayload {
    category_name?: string;
    category_desc?: string;
}

export interface CategoryLog {
    log_id: number;
    cat_id: number;
    category_name: string;
    category_desc: string;
    old_category_name?: string | null;
    old_category_desc?: string | null;
    action_type: string;
    action_time: string;
}

export interface Product {
    prod_id: number;
    prod_name: string;
    prod_cat_id: number;
    prod_price: number;
    prod_qty: number;
    description?: string | null;
    category_name?: string | null;
    banner_url?: string | null;
    platform?: string | null;
    token_price?: number | null;
    is_featured: boolean;
    is_active: boolean;
}

export interface ProductCreatePayload {
    prod_name: string;
    prod_cat_id: number;
    prod_price: number;
    prod_qty: number;
    description?: string | null;
    banner_url?: string | null;
    platform?: string | null;
    token_price?: number | null;
    is_featured?: boolean;
    is_active?: boolean;
}

export interface ProductUpdatePayload {
    prod_name?: string;
    prod_cat_id?: number;
    prod_price?: number;
    prod_qty?: number;
    description?: string | null;
    banner_url?: string | null;
    platform?: string | null;
    token_price?: number | null;
    is_featured?: boolean;
    is_active?: boolean;
}

export interface ProductLog {
    log_id: number;
    prod_name: string;
    prod_cat_id: number;
    prod_price: number;
    prod_qty: number;
    description?: string | null;
    banner_url?: string | null;
    platform?: string | null;
    token_price?: number | null;
    is_featured?: boolean;
    is_active?: boolean;
    old_prod_name?: string | null;
    old_prod_price?: number | null;
    old_prod_qty?: number | null;
    old_description?: string | null;
    old_banner_url?: string | null;
    old_platform?: string | null;
    old_token_price?: number | null;
    old_is_featured?: boolean | null;
    old_is_active?: boolean | null;
    action_type: string;
    action_time: string;
}

export interface AppUser {
    user_id: number;
    user_name: string;
    user_age: number;
    user_phone: string;
    user_pass: string;
}

export interface UserCreatePayload {
    user_name: string;
    user_age: number;
    user_phone: string;
    user_pass: string;
}

export interface UserUpdatePayload {
    user_name?: string;
    user_age?: number;
    user_phone?: string;
    user_pass?: string;
}

export interface UserLog {
    log_id: number;
    user_name: string;
    user_age: number;
    user_phone: string;
    user_pass: string;
    old_user_name?: string | null;
    old_user_age?: number | null;
    old_user_phone?: string | null;
    old_user_pass?: string | null;
    action_type: string;
    action_time: string;
}

export interface Bill {
    bill_id: number;
    user_id: string;
    sell_date: string;
    total_amt: number;
}

export interface BillCreatePayload {
    user_id: string;
    sell_date: string;
    total_amt: number;
}

export interface BillLog {
    log_id: number;
    bill_id: number;
    user_id: string;
    sell_date: string;
    total_amt: number;
    action_type: string;
    action_time: string;
}

export interface AppInfo {
    product_name: string;
    version: string;
    company: string;
    copyright: string;
    description?: string | null;
}

export interface OrderItemPayload {
    product_id: number;
    quantity: number;
}

export interface OrderPayload {
    user_id: number;
    payment_method: string;
    items: OrderItemPayload[];
}

export interface OrderItem {
    order_item_id: number;
    product_id: number;
    product_name: string;
    quantity: number;
    unit_price: number;
    token_price?: number | null;
    banner_url?: string | null;
}

export interface Order {
    order_id: number;
    user_id: number;
    user_name: string;
    status: string;
    payment_method: string;
    payment_status: string;
    total_amount: number;
    created_at: string;
    updated_at: string;
    items: OrderItem[];
}

export interface OrderListItem {
    order_id: number;
    user_name: string;
    status: string;
    payment_status: string;
    total_amount: number;
    created_at: string;
}

export interface OrderStatusPayload {
    status: string;
    payment_status: string;
}
