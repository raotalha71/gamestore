# Game Store Console - Comprehensive Project Documentation

## 1. Project Overview

The **Game Store Console** is a full-stack web application designed to manage a digital game marketplace. It serves two distinct user roles: **Administrators** and **Customers (Users)**.

-   **Administrators** use the console to manage the inventory (products and categories), oversee user accounts, track billing and revenue, and monitor system logs.
-   **Customers** access a storefront to browse games, manage a shopping cart, and place orders using various payment methods (Credit Card, Wallet Tokens, Gift Codes).

The system is built with a robust **Python (FastAPI)** backend and a modern **React (TypeScript)** frontend, utilizing **SQLite** for data persistence. It features a custom-built audit logging system that tracks changes to critical data entities (products, users, admins) via database triggers.

---

## 2. System Architecture

The application follows a client-server architecture with a clear separation of concerns.

### High-Level Architecture Diagram

```mermaid
graph TD
    Client[Client Browser (React App)]
    LB[API Gateway / Reverse Proxy (Optional)]
    API[Backend API (FastAPI)]
    DB[(SQLite Database)]
    
    Client -- HTTP/JSON --> API
    API -- SQLAlchemy ORM --> DB
    
    subgraph Frontend
        Router[React Router]
        Query[TanStack Query]
        Auth[Auth Context]
        Pages[UI Pages]
    end
    
    subgraph Backend
        Routers[API Routers]
        CRUD[CRUD Layer]
        Models[SQLAlchemy Models]
        Schemas[Pydantic Schemas]
        Triggers[DB Triggers/Logs]
    end
```

### Technology Stack

#### Backend
-   **Framework**: [FastAPI](https://fastapi.tiangolo.com/) - High-performance web framework for building APIs with Python 3.10+.
-   **ORM**: [SQLAlchemy](https://www.sqlalchemy.org/) - SQL toolkit and Object Relational Mapper.
-   **Database**: [SQLite](https://www.sqlite.org/) - Lightweight, file-based relational database.
-   **Validation**: [Pydantic](https://docs.pydantic.dev/) - Data validation and settings management using Python type hints.
-   **Authentication**: Custom role-based authentication (Admin/User).

#### Frontend
-   **Framework**: [React](https://react.dev/) - Library for building user interfaces.
-   **Build Tool**: [Vite](https://vitejs.dev/) - Next Generation Frontend Tooling.
-   **Language**: [TypeScript](https://www.typescriptlang.org/) - Typed superset of JavaScript.
-   **State Management**: [TanStack Query (React Query)](https://tanstack.com/query/latest) - Asynchronous state management for server state.
-   **Routing**: [React Router](https://reactrouter.com/) - Declarative routing for React.

---

## 3. Directory Structure

The repository now positions the backend API at the root, with the frontend application distributed as a submodule under the `app/schemas/Frontend` directory to maintain a coherent mono-repository suitable for academic assessment.

```text
app/
├── api/                # API Endpoints and Dependencies
│   ├── deps/           # Dependency Injection (DB Session)
│   └── routers/        # Route Handlers (Admins, Products, Orders, etc.)
├── core/               # Core Configuration (Settings, DB Setup)
├── crud/               # Database Access Layer (Create, Read, Update, Delete)
├── models/             # SQLAlchemy Database Models (Tables)
├── schemas/            # Pydantic Data Schemas (Request/Response Models)
│   └── Frontend/       # React Frontend Application
│       ├── public/     # Static Assets
│       └── src/        # Source Code
│           ├── api/    # Axios API Client & Service Functions
│           ├── components/ # Reusable UI Components
│           ├── context/    # Global State (Auth)
│           ├── pages/      # Application Views/Routes
│           └── types.ts    # TypeScript Type Definitions
├── database_triggers.py # Custom Audit Log Triggers
├── sync_backups.py      # Database Backup Utility
└── main.py              # Application Entry Point
.env                      # Local environment parameters (development only)
check_data.py             # Utility to inspect DB state
seed_db.py                # Script to populate DB with initial data
requirements.txt          # Python Dependencies
game.db                   # SQLite database snapshot for evaluation
```

---

## 4. Database Schema

The database is designed with relational integrity in mind, featuring primary tables for core entities and corresponding "Log" tables for audit trails.

### Core Entities

#### 1. Users (`tblUser`)
Stores customer information.
-   `UserID` (PK, Int): Unique identifier.
-   `UserName` (String): Unique login username.
-   `UserPass` (String): User password (stored as plain text for this academic project, typically hashed in production).
-   `UserAge` (Int): Demographics.
-   `UserPhone` (String): Contact info.

#### 2. Admins (`tblAdmin`)
Stores administrator credentials.
-   `AdminID` (PK, String): Unique username/ID.
-   `Password` (String): Admin password.
-   `FullName` (String): Display name.

#### 3. Categories (`tblCategory`)
Product categories (e.g., Action, RPG, Strategy).
-   `CatID` (PK, Int): Unique identifier.
-   `CategoryName` (String): Unique name.
-   `CategoryDesc` (String): Description.

#### 4. Products (`tblProduct`)
The inventory of games and items.
-   `ProdID` (PK, Int): Unique identifier.
-   `ProdName` (String): Product title.
-   `ProdCatID` (FK -> `tblCategory`): Category association.
-   `ProdPrice` (Decimal): Monetary cost.
-   `ProdQty` (Int): Inventory stock level.
-   `TokenPrice` (Int): Alternative currency cost.
-   `IsFeatured` (Bool): Flag for storefront highlighting.
-   `IsActive` (Bool): Soft delete flag.

#### 5. Orders (`tblOrder`)
Records of customer purchases.
-   `OrderID` (PK, Int): Unique identifier.
-   `UserID` (FK -> `tblUser`): The customer.
-   `TotalAmount` (Decimal): Final cost.
-   `Status` (String): Order state (Pending, Completed, Cancelled).
-   `PaymentMethod` (String): Credit Card, Tokens, etc.
-   `CreatedAt` (DateTime): Timestamp.

#### 6. Order Items (`tblOrderItem`)
Line items within an order.
-   `OrderItemID` (PK, Int): Unique identifier.
-   `OrderID` (FK -> `tblOrder`): Parent order.
-   `ProductID` (FK -> `tblProduct`): The product purchased.
-   `Quantity` (Int): Amount purchased.
-   `UnitPrice` (Decimal): Price at time of purchase.

#### 7. Bills (`tblBill`)
Legacy/Admin-generated invoices (separate from user orders).
-   `Bill_ID` (PK, Int): Unique identifier.
-   `UserID` (String): Customer identifier (string based).
-   `TotalAmt` (Decimal): Bill total.

### Audit Logging (Triggers)

For `tblUser`, `tblProduct`, `tblCategory`, `tblAdmin`, and `tblBill`, there exists a corresponding `_Log` table (e.g., `tblProductLog`).
-   **Mechanism**: Python-level event listeners (SQLAlchemy `event.listen`) in `app/database_triggers.py` intercept `after_insert`, `after_update`, and `after_delete` events.
-   **Storage**: These events write a copy of the data state, the action type (INSERT, UPDATE, DELETE), and a timestamp to the Log table.
-   **Usage**: Allows admins to view a history of changes (e.g., price changes, stock adjustments) in the dashboard.

---

## 5. Backend Components

### API Routers (`app/api/routers/`)

The API is modularized into routers, each handling a specific domain.

1.  **Auth (`auth.py`)**:
    -   `POST /auth/login`: Validates credentials against `tblAdmin` or `tblUser`. Returns a JSON payload with the user's role (`Admin` or `User`) and `user_id`.

2.  **Products (`products.py`)**:
    -   `GET /products`: Lists products with optional filtering.
    -   `POST /products`: Creates new inventory.
    -   `PUT /products/{id}`: Updates details (price, stock).
    -   `DELETE /products/{id}`: Soft deletes or removes products.
    -   `GET /products/logs`: Retrieves audit history.

3.  **Orders (`orders.py`)**:
    -   `POST /orders`: Transactional endpoint.
        -   Validates stock levels.
        -   Calculates totals.
        -   Creates `Order` record.
        -   Creates `OrderItem` records.
        -   Decrements `Product.ProdQty`.
    -   `GET /orders`: Lists orders (filtered by user for customers).

4.  **Categories (`categories.py`)**:
    -   CRUD operations for game genres.
    -   Includes a **Delete Guard**: Prevents deletion of categories that still have active products assigned to them, returning a `409 Conflict` error.

5.  **Users (`users.py`) & Admins (`admins.py`)**:
    -   Management endpoints for user accounts and administrator access.

### CRUD Layer (`app/crud/`)

This layer abstracts database interactions from the HTTP logic.
-   **`order.py`**: Contains complex logic for order creation, ensuring atomicity (all-or-nothing) when updating stock and creating order records.
-   **`product.py`**: Handles filtering logic for the storefront search.

### Database Triggers (`app/database_triggers.py`)

This module defines the audit logic. It uses SQLAlchemy's event system to automatically populate the log tables whenever a write operation occurs on the main tables. This ensures that the audit trail is reliable and doesn't depend on the API logic remembering to write to the log.

---

## 6. Frontend Components

The frontend is a Single Page Application (SPA) built with React.

### Routing (`AppRouter.tsx`)

-   **Public Routes**: Login page.
-   **Protected Routes**: Requires authentication.
    -   **Layout**: `AppLayout` provides the navigation bar and responsive shell.
    -   **Dashboard**: Overview of sales/orders.
    -   **Storefront**: The main shopping interface.
    -   **Admin Routes**: (`/admins`, `/users`, `/products`) - Only accessible if `user.role === 'Admin'`.

### State Management

-   **AuthContext**: Manages the logged-in user's session using `localStorage`. It provides `user`, `login`, `logout`, and `isAdmin` helpers to the rest of the app.
-   **TanStack Query**: Handles data fetching, caching, and synchronization.
    -   `useQuery`: Fetches data (e.g., product list).
    -   `useMutation`: Performs server side effects (e.g., placing an order).
    -   **Invalidation**: Automatically refreshes data (e.g., reloading the product list after a purchase reduces stock).

### Key Pages

1.  **Storefront (`StorefrontPage.tsx`)**:
    -   **Product Grid**: Displays games with banners, prices, and stock status.
    -   **Filtering**: Search by name and filter by category.
    -   **Cart System**: Local state manages the shopping cart (add, remove, update quantity).
    -   **Checkout**:
        -   **Admins**: Can select *which* user they are buying on behalf of.
        -   **Users**: Automatically linked to their own account.
        -   **Process**: Calls `createOrder` API.

2.  **Dashboard (`DashboardPage.tsx`)**:
    -   **Role-Based View**:
        -   **Admins**: See total revenue, total bills, and inventory counts.
        -   **Users**: See "My Spending", "Orders Placed", and a list of their recent purchases.

3.  **Billing/History (`BillsPage.tsx`)**:
    -   **Admins**: View all system bills and revenue logs.
    -   **Users**: View their personal "Purchase History" table.

---

## 7. Key Workflows

### 1. The Purchasing Flow
1.  **Browse**: User visits Storefront, filters by "RPG".
2.  **Add to Cart**: User clicks "Add to Cart" on "Elden Ring".
    -   Frontend checks `prod_qty`. If 0, button is disabled.
3.  **Checkout**: User reviews cart, selects "Credit Card", clicks "Process Payment".
4.  **API Request**: `POST /orders` sent with `user_id` and items.
5.  **Backend Processing**:
    -   Verifies user exists.
    -   Iterates items: Checks stock > Calculates cost > Deducts stock.
    -   Commits transaction.
6.  **Response**: Returns Order ID.
7.  **UI Update**: Cart clears, success message shown, product list refreshes (showing new lower stock).

### 2. The Audit Flow
1.  **Action**: Admin updates a product price from $50 to $40.
2.  **Trigger**: SQLAlchemy `after_update` event fires on `Product` model.
3.  **Log Creation**: A new row is inserted into `tblProductLog` containing:
    -   `OldProdPrice`: 50.00
    -   `ProdPrice`: 40.00
    -   `ActionType`: "UPDATE"
4.  **Review**: Admin visits the Product Management page, clicks "View Logs", and sees the price change history.

---

## 8. Setup and Installation

### Prerequisites
-   Python 3.10+
-   Node.js 18+

### Backend Setup
1.  Navigate to the repository root.
2.  Create virtual environment: `python -m venv .venv`.
3.  Activate: `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Mac/Linux).
4.  Install dependencies: `pip install -r requirements.txt`.
5.  Initialize DB: `python seed_db.py` (creates or refreshes `game.db` with reproducible data).
6.  Run Server: `uvicorn app.main:app --reload`.
    -   API will be available at `http://localhost:8000`.
    -   Docs at `http://localhost:8000/docs`.

### Frontend Setup
1.  Navigate to `app/schemas/Frontend`.
2.  Install dependencies: `npm install`.
3.  Run Dev Server: `npm run dev`.
4.  Access App: `http://localhost:5173`.

---

## 9. Future Roadmap

-   **Password Hashing**: Implement `bcrypt` for secure password storage.
-   **Payment Gateway**: Integrate Stripe or PayPal for real payment processing.
-   **Image Uploads**: Allow admins to upload product banners instead of using URLs.
-   **User Profile**: Allow users to edit their own profile (password, phone).
