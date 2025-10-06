# Technology Stack

This document lists the main technologies used in this repository and where to find them.

## Overview
- Backend: Python (FastAPI)
- Frontend: React (Create React App)
- Containerization: Docker (Dockerfile present) and root `docker-compose.yml`
- Dev tooling: Node.js / npm for the frontend, Python venv and pip for the backend

## Backend (folder: `backend`)
- Language: Python 3.11 (base image in `backend/Dockerfile`: `python:3.11-slim`)
- Web framework: FastAPI (pinned in `backend/requirements.txt`)
  - fastapi==0.104.1
- ASGI server: Uvicorn
  - uvicorn[standard]==0.24.0
- Data validation / settings: Pydantic
  - pydantic==2.5.0
- Data libraries:
  - pandas==2.1.3
  - numpy==1.24.3
- HTTP client / async requests: httpx==0.25.1
- Environment file loader: python-dotenv==1.0.0
- Requirements file: `backend/requirements.txt`
- Main entrypoint: `backend/app/main.py` (FastAPI app)
- Run command (development):
  - `python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload` (run from `backend/`)

## Frontend (folder: `frontend`)
- Framework: React 18
  - react: ^18.2.0
  - react-dom: ^18.2.0
- Tooling: Create React App (react-scripts 5.0.1)
  - react-scripts: 5.0.1
- HTTP libraries: `fetch` is used in code; `axios` is listed as a dependency (`^1.5.0`).
- package file: `frontend/package.json`
- Run command (development):
  - `npm install` then `npm start` (dev server runs on port 3000 by default)

## Infrastructure / DevOps
- Dockerfile: `backend/Dockerfile` (builds a Python 3.11 image and installs `requirements.txt`)
- docker-compose: `docker-compose.yml` present at repo root (useful to run multi-container setups)

## Ports
- Backend: 8000 (Uvicorn)
- Frontend: 3000 (React dev server)

## Notable code locations
- Backend API & logic: `backend/app/main.py`
- Backend package placeholders: `backend/app/api`, `backend/app/models`, `backend/app/services`, `backend/app/utils` (currently contain `__init__.py` files)
- Frontend entry: `frontend/src/index.js` and primary UI in `frontend/src/App.js`

## Compatibility & known considerations
- Docker + `python:3.11-slim` + `numpy`/`pandas`:
  - On slim images, building `numpy`/`pandas` from source can fail due to missing system build dependencies. If `pip install -r requirements.txt` fails inside Docker, you may need to install OS-level build tools (e.g., `build-essential`, `gfortran`, `libopenblas-dev`) or use a fuller base image that includes required libraries, or rely on manylinux wheels.
- CORS: backend enables CORS with `allow_origins=["*"]` in `app/main.py`, so browser cross-origin requests from the React dev server should be allowed.
- Frontend backend URL: `frontend/src/App.js` currently posts to `http://localhost:8000/api/v1/recommend` (hard-coded).

## Quick run notes
1. Start backend (from repository `backend/` folder):

```cmd
cd C:\Users\PRIYAM\Downloads\credit-card-intelligence-platform\backend
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

2. Start frontend (from `frontend/` folder):

```cmd
cd C:\Users\PRIYAM\Downloads\credit-card-intelligence-platform\frontend
npm install
npm start
```

3. Verify in browser:
- Frontend UI: `http://localhost:3000`
- Backend docs: `http://localhost:8000/docs`
- Backend health: `http://localhost:8000/health`

## Suggested small improvements
- Make the frontend backend URL configurable via environment variable (e.g., `REACT_APP_API_URL`) instead of hard-coding `http://localhost:8000`.
- Add a short `README.md` in `backend/` and `frontend/` with the commands above.

---
File generated automatically to document the tech stack present in this repository.
