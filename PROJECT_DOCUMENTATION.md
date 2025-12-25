Game Store Full Stack Project Documentation

1. Introduction
The Game Store project is a full stack rewrite of the original WinForms application using a FastAPI backend and a React front end. The goal is to manage administrators, users, product catalog, categories, billing, and detailed audit logging. This document explains the components, setup steps, runtime expectations, and testing guidance plainly so the system can be deployed and maintained without cross referencing other sources.

2. Repository Layout
- python_api/: FastAPI backend project root
  - app/: Source code for the API
    - api/: Feature routers, grouped by resource
      - deps/: FastAPI dependency helpers
      - routers/: Route declarations for auth, admins, users, categories, products, bills, and app information
    - core/: Configuration and database session controls
    - crud/: Database interaction layer replacing stored procedures
    - models/: SQLAlchemy ORM models mirroring the SQL Server schema
    - schemas/: Pydantic request and response models
    - main.py: FastAPI application factory and router registration
  - requirements.txt: Python dependencies
  - .env: Runtime environment variables such as the SQL connection string
  - README.md: Short setup instructions
  - PROJECT_DOCUMENTATION.md: This file
- SQLQuery.sql: SQL Server schema and seed script
- app/schemas/Frontend/: React application aligned with the API endpoints
  - src/: Front end source code
  - package.json: Node package manifest
  - .env.example: Example Vite configuration
  - README.md: Front end specific instructions

3. Backend Technology Stack
- FastAPI for HTTP routing, validation, and automatic docs
- SQLAlchemy ORM for database interactions
- PyODBC as the SQL Server driver
- Pydantic v2 for schema validation and serialization
- Uvicorn for local development server
- Python-dotenv for loading environment variables

4. Frontend Technology Stack
- React 18 with TypeScript for the SPA
- Vite as the bundler and dev server
- React Router for routing
- TanStack Query for data fetching and caching
- Axios for HTTP requests
- Basic handcrafted CSS for layout and typography

5. Database Overview
The database schema matches the WinForms application. Tables include tblAdmin, tblUser, tblCategory, tblProduct, tblBill, tblAppInfo, and corresponding log tables (tblAdminLog, tblUserLog, tblCategoryLog, tblProductLog, tblBillLog). Each log table is maintained through SQL Server triggers to capture inserts, updates, and deletes. Stored procedures exist for CRUD-like behavior but the Python layer uses direct ORM statements and honors the same constraints as the stored procedures. The SQL script also seeds an admin user (owner / 1234) and base application metadata.

6. Required Software
Backend requirements:
- Python 3.11 or newer
- SQL Server Express or another SQL Server edition with TCP/IP enabled
- Microsoft ODBC Driver 18 for SQL Server
- PowerShell or a terminal environment

Frontend requirements:
- Node.js 20 LTS or newer
- npm 10 or newer

Optional tools:
- SQL Server Management Studio or Azure Data Studio for running SQL scripts
- Postman or curl for manual API testing

7. Environment Preparation Steps
7.1. Configure SQL Server
- Install SQL Server Express with SQL Server Browser.
- Enable TCP/IP protocol using SQL Server Configuration Manager.
- Start SQL Server (SQLEXPRESS) and SQL Server Browser services.
- Create a database named game.
- Execute SQLQuery.sql against the game database. This creates tables, triggers, stored procedures, and seed data.

7.2. Prepare the Python environment
- Navigate to python_api/.
- Create a virtual environment: python -m venv .venv
- Activate it (PowerShell): .venv\Scripts\Activate.ps1
- Upgrade pip: python -m pip install --upgrade pip
- Install dependencies: pip install -r requirements.txt
- Create or update .env to point to the SQL Server instance. Example:
  DATABASE_URL=mssql+pyodbc://@localhost\SQLEXPRESS/game?driver=ODBC+Driver+18+for+SQL+Server&Trusted_Connection=yes&TrustServerCertificate=yes
- Keep echo_sql set to False unless debugging SQL queries.

7.3. Prepare the React environment
- Navigate to app/schemas/Frontend/.
- Install packages: npm install
- Copy .env.example to .env and adjust VITE_API_URL if the backend is not on http://localhost:8000.

8. Running the Backend
- From python_api/, ensure the virtual environment is active.
- Start the API server: uvicorn app.main:app --reload
- Verify startup logs indicate the application has started and is watching the project directory.
- Visit http://localhost:8000/docs to confirm the automatic interactive documentation is available.

9. Running the Frontend
- From app/schemas/Frontend/, run npm run dev.
- Vite prints the local development URL (default http://localhost:5173).
- Open the URL in a browser and confirm the login page is visible.
- Use owner / 1234 as the first administrator credentials after the SQL script is executed.

10. API Overview
- POST /auth/login: Accepts role, username, password. Returns username, role, full_name.
- GET /admins: List administrators. Admin role required.
- POST /admins: Create a new admin. Requires unique AdminID.
- PUT /admins/{admin_id} and DELETE /admins/{admin_id}: Update or remove admins.
- GET /admins/logs: Read admin log history.
- GET /users and POST /users: Manage users. Admin role required.
- PUT /users/{user_id}, DELETE /users/{user_id}, GET /users/logs: Modify users and view logs.
- GET /categories, POST /categories, PUT /categories/{cat_id}, DELETE /categories/{cat_id}, GET /categories/logs: Manage categories.
- GET /products with optional category filter, POST /products, PUT /products/{prod_id}, DELETE /products/{prod_id}, GET /products/logs: Manage product catalog.
- GET /bills, POST /bills, GET /bills/logs: View and record sales bills.
- GET /app-info: Retrieve application metadata.
- GET /: Health check returning a simple status object.

11. Frontend Structure Explained
- src/main.tsx: React entry point mounting App.
- src/App.tsx: Provides QueryClient, AuthProvider, BrowserRouter, and AppRouter.
- src/context/AuthContext.tsx: Handles login state, persisting session in localStorage, enforcing role-based checks.
- src/router/AppRouter.tsx: Defines routes for login, dashboard, and admin-only sections. ProtectedRoute restricts access to authenticated users. Admin pages require isAdmin flag.
- src/pages/: Each file corresponds to a screen. AdminsPage, UsersPage, CategoriesPage, ProductsPage, BillsPage, DashboardPage, LoginPage.
- src/components/: Reusable UI building blocks (layout, form inputs, feedback messages, spinner, table wrapper).
- src/api/: Axios clients for each resource. Methods map one-to-one to the backend endpoints.
- src/utils/: Helpers for formatting and data transformation.
- src/assets/: Static assets such as images or icons when added.

12. Authentication Flow
- LoginPage posts credentials to /auth/login.
- Successful response stores session { username, role, full_name } in localStorage using AuthContext.
- AuthContext exposes login, logout, isAuthenticated, isAdmin. Protected routes require isAuthenticated. Admin-only routes verify isAdmin.
- Logout clears localStorage entry and resets context state.

13. Data Fetching and Mutation Strategy
- TanStack Query handles caching, background refresh, and error states.
- Each resource page defines queries (useQuery) and mutations (useMutation) for CRUD actions.
- After successful mutation, relevant queries are invalidated to refresh data without manual state juggling.
- ErrorMessage component converts Axios errors to readable text using getErrorMessage from api/client.ts.

14. Deployment Considerations
- Configure environment variables using actual file-based .env for both backend and frontend builds.
- In production, avoid Trusted_Connection and supply explicit SQL credentials or use managed identity solutions.
- For HTTPS backend, adjust VITE_API_URL and FastAPI server configuration accordingly.
- Consider using gunicorn + uvicorn workers for production deployment instead of the development server.
- Use a reverse proxy (nginx, IIS, Azure App Service) to serve both API and static React build.

15. Testing Guidance
- Unit testing is not yet included. Add pytest for backend and vitest or jest for frontend.
- Manual smoke testing steps:
  1. Login as admin.
  2. Create a new category, product, admin, and user.
  3. Record a bill.
  4. Verify logs update for each resource.
  5. Log out and log in as a normal user. Ensure admin pages are inaccessible.

16. Troubleshooting
- SQL connection errors: confirm service name, firewall rules, TCP/IP, and driver version. Test with sqlcmd.
- Uvicorn ModuleNotFoundError: make sure current directory is python_api/ and virtual environment activated.
- Pydantic BaseSettings import error: ensure pydantic-settings is installed and config imports from pydantic_settings.
- React 404 on refresh: configure server to fallback to index.html in production or use BrowserRouter basename if hosted on a subpath.
- CORS issues: enable FastAPI middleware if front end is served from a different origin. `from fastapi.middleware.cors import CORSMiddleware` plus `app.add_middleware` with allowed origins.

17. Future Enhancements
- Replace plain text passwords with hashing in both SQL script and API logic.
- Implement JWT-based authentication for stronger session control.
- Add pagination and search on large tables.
- Build automated CI pipeline for linting and testing.
- Integrate role-based authorization beyond Admin/User dichotomy.
- Add reporting endpoints for sales totals and inventory valuation.
- Convert stored procedures to pure ORM or remove if not needed.
- Internationalize the React interface if targeting multiple locales.

18. Maintenance Notes
- Keep dependencies updated regularly (pip list --outdated, npm outdated).
- Monitor SQL Server logs for trigger errors; triggers assume data integrity enforced by API validations.
- Regularly backup the game database especially before applying schema changes.
- Document new features in this file to keep a single source of truth.
- Follow semantic versioning when deploying updates to track compatibility with the front end.

19. Conclusion
The project delivers a complete migration path from a desktop-oriented WinForms solution to a modern web stack. By following the setup steps for SQL Server, FastAPI, and React, the system becomes fully operational with authentication, inventory, user management, billing, and auditing. This document should remain accessible and updated as the project evolves to ensure newcomers can bring the environment online quickly and understand how each piece interacts.
