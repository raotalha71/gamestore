# Game Store Console – Academic Project Report

This document summarizes the Game Store Console capstone project, a full-stack learning artifact that re-engineers a desktop game store database into a modern web application. The system demonstrates end-to-end proficiency with service-oriented architecture, database design, and human–computer interaction for academic evaluation.

## 1. Executive Summary

The Game Store Console provides administrators with inventory, billing, and user-management capabilities while allowing customers to browse titles, maintain a cart, and submit purchases. The backend is implemented with FastAPI, SQLAlchemy, and SQLite; the frontend is implemented with React, TypeScript, and Vite. Automated database triggers record audit events for accountability. The project evidences requirement elicitation, layered architecture, and secure data handling within an educational context.

## 2. Repository Layout

```
app/                      FastAPI application package
  api/                    Feature routers and dependency providers
  core/                   Configuration objects and database session helpers
  crud/                   Reusable data-access functions
  models/                 SQLAlchemy ORM mappings
  schemas/                Pydantic request/response contracts
  schemas/Frontend/       React + Vite single page application
.env                      Sample environment configuration (development only)
check_data.py             Exploratory database inspection script
COMPREHENSIVE_PROJECT_DOCUMENTATION.md  Extended academic report
PROJECT_DOCUMENTATION.md  Condensed module-level documentation
README.md                 This academic summary
requirements.txt          Python dependency manifest
seed_db.py                Database seeding routine with exemplar data
game.db                   SQLite database file (seeded dataset)
```

## 3. Technology Stack and Rationale

- **Backend**: FastAPI (async I/O and OpenAPI documentation), SQLAlchemy ORM, Pydantic validation, SQLite relational persistence.
- **Frontend**: React 18 with TypeScript for type-safe UI development, TanStack Query for asynchronous state, React Router for navigation.
- **Tooling**: Vite for rapid builds, Uvicorn for ASGI serving, Python virtual environments for reproducible dependency management.

The stack was selected to align with industry practices while remaining accessible to academic lab environments.

## 4. Environment Preparation

1. Ensure Python 3.11 or newer is installed.
2. Create and activate a virtual environment: `python -m venv .venv` followed by `.venv\Scripts\activate` on Windows.
3. Install backend dependencies: `pip install -r requirements.txt`.
4. Populate a `.env` file in the project root with the SQLite URL (example: `DATABASE_URL=sqlite:///game.db`). The file is excluded from version control; never store production credentials.

An initial dataset is provided in `game.db`. To recreate it from source, execute `python seed_db.py` after configuring the environment.

## 5. Running the System

### Backend API

Launch the FastAPI server with `uvicorn app.main:app --reload`. Interactive documentation becomes available at `http://localhost:8000/docs`, supporting exploratory testing during assessment.

### Frontend Application

1. Navigate to `app/schemas/Frontend`.
2. Install dependencies with `npm install`.
3. Start the development server via `npm run dev` and access the interface at `http://localhost:5173`.

## 6. Functional Scope

- **Authentication**: `/auth/login` validates users or administrators and returns role metadata for client-side access control.
- **Administration**: Endpoints under `/admins`, `/users`, `/categories`, `/products`, and `/bills` offer CRUD capabilities mirroring the original SQL Server design.
- **Ordering Workflow**: `/orders` orchestrates transactional order placement, stock deduction, and payment metadata recording.
- **Auditability**: `/products/logs`, `/users/logs`, and related endpoints expose trigger-driven history for compliance reviews.

## 7. Data Management and Integrity

The relational schema preserves referential integrity between users, products, categories, orders, and bills. SQLAlchemy events in `app/database_triggers.py` materialize change histories into parallel log tables, providing forensic evidence during grading and meeting non-functional auditing requirements.

## 8. Testing and Verification

- Manual verification through the interactive Swagger UI.
- Seed scripts supply deterministic data for reproducible evaluation.
- Future enhancements include automated pytest suites, contract testing for the API, and React component tests.

## 9. Academic Contribution

The project showcases competency across the software development lifecycle: requirements mapping, architectural specification, implementation, configuration management with Git, and deployment preparation. It can be presented as a comprehensive coursework submission or as supporting evidence during viva voce examinations.

## 10. Future Work

- Integrate secure password hashing (e.g., bcrypt) and token-based authentication.
- Migrate to PostgreSQL or SQL Server for enterprise-scale deployment.
- Introduce CI pipelines for automated testing and linting.
- Extend analytics dashboards for richer administrative insights.

For detailed diagrams, workflow descriptions, and research citations, consult `COMPREHENSIVE_PROJECT_DOCUMENTATION.md`.
