# Arpit Jain — Internal Control & Audit Portfolio

Full-stack portfolio web application built with **Python (`uv` + FastAPI)**, **PostgreSQL (`arpitportfolio`)**, **Ollama (`llama3.2:3b`)**, and an **Angular** frontend styled after the clean institutional portal design of [`rohitjain-resume.vercel.app`](https://rohitjain-resume.vercel.app/).

## Architecture & Ports

| Service | Tech | Local Port | Docker Port |
| --- | --- | --- | --- |
| Frontend SPA | Angular 19 + Bootstrap 5.3 + Nginx | `4200` / `7005` | `7005` |
| Backend API | Python 3.12 (`uv`) + FastAPI | `7006` | `7006` |
| Database | PostgreSQL (`arpitportfolio`) | `5432` | `7007` |
| Local AI | Ollama (`llama3.2:3b`) | `11434` | `host.docker.internal:11434` |

## Local Development (`uv` + PostgreSQL + Angular)

1. Copy `.env.example` to `.env` and confirm your PostgreSQL credentials (`DB_NAME=arpitportfolio`).
2. Create and sync the Python virtual environment with `uv`:
   ```bash
   uv venv --python 3.12
   uv sync --python 3.12
   uv run uvicorn backend.main:app --host 0.0.0.0 --port 7006 --reload
   ```
3. Run the Angular frontend:
   ```bash
   cd frontend
   npm install
   npm start
   ```

## Docker Deployment (Ports 7005, 7006, 7007)

```bash
docker compose up --build -d
```
- Web UI: `http://localhost:7005`
- API Health: `http://localhost:7006/api/health`
- PostgreSQL: `localhost:7007` (`DB_NAME=arpitportfolio`)

## Developer Credit

Engineered by **Rohit Jain** — AI Automation Architect & Senior Software Engineer ([rohitjain-resume.vercel.app](https://rohitjain-resume.vercel.app/)).
