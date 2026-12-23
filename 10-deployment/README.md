# 10 — Deployment

## Render deployment checklist

1. Push the project to a GitHub repository.
2. In Render, create a new Web Service and connect the repository.
3. Set the Root Directory to `09-projects/task_manager_api`.
4. Runtime: Python (if deploying from source, not Docker).
5. Build command: `pip install -r requirements.txt`
6. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
7. Add environment variables:
   - `MONGODB_URL` — your MongoDB Atlas connection URI
   - `DATABASE_NAME` — e.g. `task_manager`
8. Ensure Atlas Network Access allows the deployed service to connect. Prefer
   a secure network configuration; do not leave broad access enabled longer
   than necessary.
9. Deploy, inspect logs, then test `/health` and `/docs`.

## Why environment variables?

The app needs the database address and database name at runtime. Docker packages
the application; it does not automatically provide your cloud database
credentials. Environment variables keep configuration outside source code.

For a Docker-based Render service, Render builds from the Dockerfile. Configure
the same required environment variables in the service settings.

## Security
Never commit `.env`, credentials, JWT secrets or API keys. If a secret was
committed or shared, rotate it immediately.
