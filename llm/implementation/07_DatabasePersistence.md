
# Implement Database Persistence

I will replace the mock data in the backend with real database persistence using SQLAlchemy (Async) and PostgreSQL. I will define the schema, set up the connection logic, and rewrite the routers to query the database.

## User Review Required
None.

## Proposed Changes
### Database Setup
#### [NEW] [server/app/database.py](file:///home/gebz/projects/kiwi/server/app/database.py)
-   Create `AsyncSessionLocal` and `engine`.
-   Define `Base` class for models.
-   Create `get_db` dependency.

#### [NEW] [server/app/models.py](file:///home/gebz/projects/kiwi/server/app/models.py)
-   Define `User`, `Ticket`, `TicketMessage` models mapping to the OpenAPI schema.

### Application Logic
#### [MODIFY] [server/app/main.py](file:///home/gebz/projects/kiwi/server/app/main.py)
-   Include startup event to create tables (simplest approach for now vs Alembic).

#### [MODIFY] [server/app/routers/auth.py](file:///home/gebz/projects/kiwi/server/app/routers/auth.py)
-   Check DB for user credentials (I will seed default users on startup if they don't exist).

#### [MODIFY] [server/app/routers/tickets.py](file:///home/gebz/projects/kiwi/server/app/routers/tickets.py)
-   Rewrite CRUD operations to use SQLAlchemy async sessions.

#### [MODIFY] [server/app/routers/stats.py](file:///home/gebz/projects/kiwi/server/app/routers/stats.py)
-   Rewrite stats aggregation to use SQL queries.

## Verification Plan
### Automated Tests
-   Restart Docker containers.
-   Call API endpoints and verify data persist across restarts.
