# City Engineering Assistant

Monorepo for a city engineering **research assistant**: a Python **AI harness API**, **PostgreSQL**, and a **React** (Vite) frontend. See **`.cursorrules`** for product purpose and architectural decisions.

## Prerequisites

- Docker with Compose v2
- (Optional) Node 20+ and Python 3.12+ for local development outside containers

## Quick start (Compose)

1. Copy environment template: `cp .env.example .env`
2. Start stack: `docker compose up --build`
3. Open the UI at `http://localhost:8080` (default `WEB_PORT`)
4. API (direct): `http://localhost:8000` — health: `GET /health`

The `worker` service starts automatically and processes queued ingestion jobs in the background.

## Local S3-compatible storage (MinIO)

Compose includes a local S3-compatible service for development:

- API endpoint: `http://localhost:9000`
- Console UI: `http://localhost:9001`
- Defaults from `.env.example`: access key `minioadmin`, secret `minioadmin`

Create the bucket named by `AWS_S3_BUCKET_NAME` (default `zip-temp-dev`) in the MinIO console before testing uploads that write to object storage.

## Local development (without rebuilding `web`)

- Start only database (and optionally API/worker): `docker compose up db`, `docker compose up db api`, or `docker compose up db api worker`
- Backend: from `backend/`, create a venv, install `requirements.txt`, run `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
- Frontend: from `frontend/`, `npm install`, set `VITE_API_BASE_URL` (for example `http://localhost:8000`), then `npm run dev`

## Frontend API target

The frontend reads `VITE_API_BASE_URL` at build-time and sends API requests directly to:

- `${VITE_API_BASE_URL}/chat`
- `${VITE_API_BASE_URL}/upload_zip`

For local Docker compose, set `VITE_API_BASE_URL=http://localhost:8000` in `.env`.

## Layout

- `frontend/` — Vite + React + TypeScript, nginx production image
- `backend/` — FastAPI app (`app/`), Alembic migrations (`alembic/`), `scripts/`, `tests/`
