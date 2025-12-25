# Game Store FastAPI Backend

This Python implementation reproduces the original WinForms game store database project as a REST API. It exposes endpoints for admins, users, categories, products, billing, logs, and authentication while reusing the same SQL Server schema.

## Project Layout

```
python_api/
├── app/
│   ├── api/           # FastAPI routers grouped by feature
│   ├── core/          # Configuration + database session helpers
│   ├── crud/          # Thin data-access layer mirroring stored-proc logic
│   ├── models/        # SQLAlchemy ORM mappings for all tables
│   ├── schemas/       # Pydantic request/response models
│   └── main.py        # FastAPI application entry point
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

## Prerequisites

- Python 3.11+
- Access to the SQL Server instance that hosts the `game` database created from `SQLQuery.sql`
- ODBC Driver 17 (or newer) for SQL Server installed on Windows

## Environment Setup

1. Create and activate a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file next to `app/core/config.py` with your connection string:
   ```env
   DATABASE_URL=mssql+pyodbc://user:password@DESKTOP-GM6BJCN\SQLEXPRESS/game?driver=ODBC+Driver+17+for+SQL+Server&TrustServerCertificate=yes
   ```
   Adjust credentials, host, and driver name as needed.

## Running the API

```bash
uvicorn app.main:app --reload
```

The API will be available at http://localhost:8000. The interactive docs live at http://localhost:8000/docs.

## Feature Parity Highlights

- `/auth/login` reproduces the admin/user login checks.
- `/admins`, `/users`, `/categories`, `/products`, `/bills` expose CRUD endpoints aligned with the stored procedures.
- `/admins/logs`, `/users/logs`, `/categories/logs`, `/products/logs`, `/bills/logs` surface the trigger-driven audit tables.
- `/app-info` replaces the WinForms About dialog.

## Next Steps

- Secure the login workflow with proper hashing/tokens for production use.
- Add automated tests for the critical endpoints.
- Pair the API with a React or other frontend to mimic the WinForms screens if required.
