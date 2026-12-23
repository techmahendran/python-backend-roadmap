# Task Manager API — Complete Practice Project

## Features
- Create, list, retrieve, update and delete tasks.
- Pydantic request validation.
- MongoDB persistence.
- Swagger/OpenAPI docs.
- Docker Compose with MongoDB health check.
- Basic schema tests.

## Local run

```bash
cd 09-projects/task_manager_api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

For local Python execution, set `MONGODB_URL=mongodb://localhost:27017` in `.env`.
Open `http://127.0.0.1:8000/docs`.

## Docker run

```bash
cp .env.example .env
docker compose up --build
```

Inside Compose, the API reaches MongoDB using the service hostname `mongodb`.
Do not use `localhost` as the MongoDB host from inside the API container.

## API endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/` | Welcome |
| GET | `/health` | Health check |
| POST | `/tasks/` | Create |
| GET | `/tasks/` | List |
| GET | `/tasks/{task_id}` | Get one |
| PUT | `/tasks/{task_id}` | Update |
| DELETE | `/tasks/{task_id}` | Delete |

## Next improvements
Add user registration/login, ownership checks, structured logging, pagination
metadata, indexes, integration tests with a disposable test database, CI/CD,
and deployment secrets. Do not expose the database port publicly in production.
