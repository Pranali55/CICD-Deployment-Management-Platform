# CI/CD Deployment Management Platform

A portfolio-ready CI/CD management dashboard built with Python, FastAPI, SQLAlchemy and SQLite. Register repositories, trigger simulated pipeline runs, and inspect deployment status and logs through a web dashboard and REST APIs.

## Features

- Register and list software projects/repositories
- Track default branch and deployment environment
- Trigger simulated deployment runs
- Pipeline stages represented in execution logs: checkout, build, test and deploy
- Run history, status tracking and dashboard KPIs
- REST APIs with Swagger/OpenAPI docs
- Responsive dashboard with deployment log viewer
- SQLite by default; database URL can be changed for PostgreSQL
- Pytest API tests and Docker support

## Technology stack

Python 3.11+, FastAPI, SQLAlchemy 2, SQLite, Pydantic, HTML, CSS, JavaScript, Chart.js, Pytest, Docker.

## Windows setup (PowerShell)

### 1. Requirements
Install Python 3.11+ and optionally Docker Desktop.

### 2. Create virtual environment

```powershell
py -3.11 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure environment

```powershell
Copy-Item .env.example .env
```

SQLite is used by default. The database file is created automatically on first startup.

### 4. Start the application

```powershell
uvicorn app.main:app --reload
```

Open:
- Dashboard: http://127.0.0.1:8000
- Swagger API docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## Run tests

```powershell
pytest -v
```

Tests use an isolated in-memory SQLite database.

## Docker

```powershell
docker compose up --build
```

Open http://127.0.0.1:8000. Stop using `docker compose down`.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/api/projects` | Register project |
| GET | `/api/projects` | List projects |
| GET | `/api/projects/{id}` | Project details |
| GET | `/api/projects/{id}/summary` | Project deployment summary |
| GET | `/api/projects/{id}/runs` | Project run history |
| POST | `/api/projects/{id}/deployments` | Trigger simulated pipeline |
| GET | `/api/deployments/{id}` | Deployment details |
| GET | `/api/deployments/{id}/logs` | Deployment logs |
| GET | `/api/dashboard/summary` | Platform KPIs |

