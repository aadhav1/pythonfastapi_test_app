# Task Manager API — DevOps Deployment Lab

A beginner-friendly FastAPI project for practising automated tests, container builds, and separate DEV and TEST deployments.

## 1. Run locally without Docker

Requires Python 3.10+ (Python 3.12 recommended).

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux:
source .venv/bin/activate

pip install -r requirements-dev.txt
pytest -v
uvicorn app.main:app --reload
```

Open:
- API docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## 2. Deploy to DEV using Docker Compose

```bash
docker compose -f compose.dev.yml up -d --build
docker compose -f compose.dev.yml ps
```

Verify:
```bash
curl http://localhost:8000/health
```
Expected environment value: `dev`.

## 3. Deploy to TEST

Run this separately from DEV:

```bash
docker compose -f compose.test.yml up -d --build
docker compose -f compose.test.yml ps
```

Verify:
```bash
curl http://localhost:8001/health
```
Expected environment value: `test`.

Both environments can run at the same time because they use different host ports and container names.

To stop them:
```bash
docker compose -f compose.dev.yml down
docker compose -f compose.test.yml down
```

## 4. API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Deployment health check |
| GET | `/tasks` | List tasks |
| POST | `/tasks` | Create a task |
| GET | `/tasks/{id}` | Get one task |
| PUT | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

Example create request:
```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Learn CI/CD","description":"Deploy my first API"}'
```

## 5. Suggested learning exercises

1. Run `pytest -v` and understand each test.
2. Intentionally break an endpoint and confirm the pipeline fails.
3. Push the project to GitLab and inspect the `run_tests` job.
4. Configure a GitLab Runner that can build containers; the included Docker-in-Docker example requires a suitably configured runner.
5. Replace the deployment placeholder commands with commands for your own DEV host.
6. Deploy the same tested image to TEST after DEV verification.
7. Add a test that rejects a task title longer than 100 characters.
8. Add a `/version` endpoint and verify it after deployment.

## Important limitations

This is a learning project: task data is held in memory and resets when the process restarts. It is not production-ready. The included GitLab pipeline has real test and image-build stages, but deployment jobs are intentionally placeholders. Configure registry login, image push/pull, runner privileges, host access, and secrets before using it for remote deployment.

The two Compose files build the same source independently for simplicity. For a more realistic promotion workflow, build once, push an immutable image tagged with the commit SHA, then deploy that exact image to DEV and TEST.
