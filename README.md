# BudgetPulse: Expense Tracker with Budget Alerts

Track expenses, set a monthly budget per category, and get alerts at **80%** (warning) and **100%** (over budget).

**Stack:** React (Vite) · FastAPI · MongoDB

## Architecture (three-tier)

```
 Presentation        Business logic              Data access           Data
 ────────────        ──────────────              ───────────           ────
 React pages    →    routes → controllers   →    repositories     →    MongoDB
 + components        (HTTP)   (rules, alerts)    (queries only)
```

| Layer | Where | Responsibility |
|---|---|---|
| Presentation | `frontend/src` | Responsive UI. `pages/` compose `components/`; `services/` is the only code that calls the API; `hooks/useApi` handles loading and errors. |
| Business logic | `backend/routes`, `controllers`, `utils/alerts.py` | Routes translate HTTP. Controllers hold the rules (validation, alert thresholds, summaries) and know nothing about HTTP or Mongo. |
| Data access | `backend/repositories`, `database/mongo.py` | The only code that touches MongoDB. Controllers receive repositories through `dependencies.py`, so tests can swap in fakes. |

## Project structure

```
backend/
├── main.py            # app entry point, CORS, error handlers
├── config.py          # env settings
├── dependencies.py    # builds controllers with their repositories
├── models/            # Pydantic schemas (validation + response shape)
├── routes/            # HTTP endpoints
├── controllers/       # business logic
├── repositories/      # MongoDB queries
├── database/          # connection + indexes
├── utils/             # alert rules, helpers, domain errors
└── tests/             # unit tests with in-memory fakes
frontend/src/
├── pages/  components/  services/  hooks/  context/  routes/  utils/  assets/
```

## Features

- Add, edit, and delete expenses (amount, category, date, note)
- Monthly budget per category
- Alerts: warning at 80%, over budget at 100%, shown as banners and progress bars
- Monthly overview with a spending-by-category chart
- Filter expenses by month and category
- Responsive layout, light and dark mode

## Prerequisites

- Python 3.11+
- Node.js 18+
- MongoDB running on `localhost:27017` (local install or a free MongoDB Atlas cluster)

## Run locally

**1. Backend**

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # Windows: copy .env.example .env
uvicorn main:app --reload
```

The API runs at http://localhost:8000, with interactive API docs at http://localhost:8000/docs (Swagger UI) and http://localhost:8000/redoc (ReDoc).

**2. Frontend** (in a second terminal)

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. The dev server proxies `/api` to the backend, so there is nothing else to configure.

## Configuration

`backend/.env`

| Variable | Default | Purpose |
|---|---|---|
| `MONGO_URI` | `mongodb://localhost:27017` | MongoDB connection string (use your Atlas URI if hosted) |
| `DB_NAME` | `expense_tracker` | Database name |
| `CORS_ORIGINS` | `http://localhost:5173` | Comma-separated allowed origins |

`frontend/.env` (optional): set `VITE_API_URL` only if the API is hosted somewhere other than the dev proxy.

## Tests

```bash
cd backend
pytest
```

Covers the alert thresholds, expense CRUD, filters, budget upsert, and the monthly summary. No database is needed because tests use in-memory fakes.

## API

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/expenses` | Create an expense |
| GET | `/api/expenses?month=YYYY-MM&category=Food` | List, with optional filters |
| GET / PUT / DELETE | `/api/expenses/{id}` | Read, update, delete |
| PUT | `/api/budgets` | Set a budget (replaces the limit if one exists for that category and month) |
| GET | `/api/budgets?month=YYYY-MM` | List budgets for a month |
| DELETE | `/api/budgets/{id}` | Remove a budget |
| GET | `/api/summary?month=YYYY-MM` | Totals per category, status, and alerts |

Errors return `{"detail": "..."}` with status 404 (not found) or 422 (invalid input).

## Design decisions

- **Alert rules live in one backend module** (`utils/alerts.py`). The UI never re-implements them; it only renders the `status` and `alerts` the API returns.
- **Repositories return plain dicts** with a string `id`, so Mongo types such as `ObjectId` never leak into the business layer.
- **Dates are stored as `YYYY-MM-DD` strings.** Month filtering becomes a simple range query and avoids timezone surprises.
- **Unique index on (category, month)** for budgets, enforced by the database and handled with an upsert.
- **Domain errors** (`NotFoundError`, `InvalidInputError`) keep controllers independent of FastAPI; `main.py` maps them to HTTP codes.
- **Fixed category list** (backend enum, mirrored in `frontend/src/utils/constants.js`) keeps validation and charts simple.

## Trade-offs and next steps

- Single user, no authentication. Next: JWT auth and a `user_id` on every document.
- Currency is fixed to INR. Next: a per-user currency setting.
- No frontend tests yet. Next: Vitest and React Testing Library for the forms.
- Repositories are only covered indirectly. Next: integration tests against a test MongoDB.