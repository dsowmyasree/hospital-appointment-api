# Hospital Appointment Management API

FastAPI + SQLAlchemy + Alembic + Pytest + Docker project.

## Run locally

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

Open:
- http://127.0.0.1:8000
- http://127.0.0.1:8000/docs

## Test

```powershell
pytest
ruff check app tests
bandit -r app
```

## Docker

```powershell
docker build -t hospital-appointment-api .
docker run --rm -p 8000:8000 hospital-appointment-api
```

## GitHub Actions

Create these repository secrets:
- DOCKERHUB_USERNAME
- DOCKERHUB_TOKEN

Push to `main` to run linting, tests/coverage, Bandit, Docker build, and Docker Hub publishing.
