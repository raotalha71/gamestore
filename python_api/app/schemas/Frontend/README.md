# React + TypeScript + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Babel](https://babeljs.io/) (or [oxc](https://oxc.rs) when used in [rolldown-vite](https://vite.dev/guide/rolldown)) for Fast Refresh
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/) for Fast Refresh

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend updating the configuration to enable type-aware lint rules:

```js
export default defineConfig([
  # Game Store Admin Console

  React and TypeScript single-page application for the FastAPI Game Store backend. The UI offers secure authentication, admin-only management tools, and billing insights for daily operations.

  ## Features

  - Role-aware routing with protected areas for admin-only management screens.
  - Data fetching and caching through TanStack Query with optimistic updates on mutations.
  - Reusable layout, table, and form components styled with lightweight custom CSS.
  - Activity log viewers for admins, categories, products, users, and billing.
  - Environment-based API endpoint configuration via Vite runtime variables.

  ## Prerequisites

  - Node.js 20 LTS or newer
  - npm 10+
  - Running instance of the FastAPI backend (defaults to http://localhost:8000)

  ## Getting Started

  1. Install dependencies

     ```bash
     npm install
     ```

  2. Configure the API base URL

     ```bash
     cp .env.example .env
     ```

     Update `VITE_API_URL` if the backend runs on a different host or port.

  3. Start the Vite dev server

     ```bash
     npm run dev
     ```

  4. Build for production

     ```bash
     npm run build
     ```

  5. Preview the production build locally

     ```bash
     npm run preview
     ```

  ## Environment Variables

  | Variable        | Description                                      | Default                |
  | --------------- | ------------------------------------------------ | ---------------------- |
  | `VITE_API_URL`  | Base URL for the FastAPI backend REST endpoints. | `http://localhost:8000` |

  ## Project Structure

  - `src/api` – Axios client and strongly typed request helpers per resource.
  - `src/components` – Layout primitives (card, table, form, feedback widgets).
  - `src/context` – Authentication context with persistent session storage.
  - `src/pages` – Route-level screens for dashboard, admins, users, categories, products, and bills.
  - `src/router` – Route definitions with public, protected, and admin-only guards.

  ## Linting

  Run ESLint on the entire project:

  ```bash
  npm run lint
  ```

  ## Authentication Notes

  - Sessions are stored in `localStorage` under the `game-store-auth` key.
  - Logging out clears the local session without calling the backend.

  ## Backend Alignment

  - All API helpers expect the REST contract implemented in the FastAPI project created earlier in this workspace.
  - Admin-only sections (Admins, Users, Categories, Products) require accounts with the `Admin` role.
