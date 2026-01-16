
# Initialize Backend Service

I will set up the initial backend infrastructure using FastAPI and PostgreSQL, ensuring the data directory is gitignored as requested.

## User Review Required
None.

## Proposed Changes
### Project Config
#### [MODIFY] [.gitignore](file:///home/gebz/projects/kiwi/.gitignore)
-   Add `pg_data/` to ignore local database files.

#### [MODIFY] [docker-compose.yml](file:///home/gebz/projects/kiwi/docker-compose.yml)
-   Change database volume to use local `./pg_data` bind mount for easier access/reset.
-   Ensure server service points to the correct Dockerfile/context.

### Backend Code
#### [NEW] [server/requirements.txt](file:///home/gebz/projects/kiwi/server/requirements.txt)
-   Add `fastapi`, `uvicorn`, `sqlalchemy`, `asyncpg`, `pydantic`, `pydantic-settings`.

#### [NEW] [server/app/main.py](file:///home/gebz/projects/kiwi/server/app/main.py)
-   Initialize `FastAPI` app.
-   Configure CORS for client communication.
-   Include placeholder routers.

#### [NEW] [server/app/routers/auth.py](file:///home/gebz/projects/kiwi/server/app/routers/auth.py)
-   Mock implementations of `/auth/login`, `/auth/logout`, `/auth/me`.

#### [NEW] [server/app/routers/tickets.py](file:///home/gebz/projects/kiwi/server/app/routers/tickets.py)
-   Mock implementations of ticket CRUD endpoints.

#### [NEW] [server/app/routers/stats.py](file:///home/gebz/projects/kiwi/server/app/routers/stats.py)
-   Mock implementations of dashboard stats.

## Verification Plan
### Automated Tests
-   Run `docker compose up --build`.
-   Verify FastAPI docs are accessible at `http://localhost:8000/docs`.
-   Verify Postgres is running and data file is created in `pg_data/` (and ignored by git).
