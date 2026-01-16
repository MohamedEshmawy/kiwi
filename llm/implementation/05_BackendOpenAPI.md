
# Define Backend API Specification

I will create an OpenAPI 3.0 specification to define the contract between the Vue frontend and the future FastAPI backend. This spec will cover authentication, ticket management, user management, and dashboard statistics.

## User Review Required
**API Design**: Please review the proposed endpoints and data models in the `openapi.yaml` file once drafted.

## Proposed Changes
### Backend Structure
#### [NEW] [server/openapi.yaml](file:///home/gebz/projects/kiwi/server/openapi.yaml)
-   **Auth**: `/auth/login`, `/auth/logout`, `/auth/me`
-   **Tickets**:
    -   `GET /tickets`: List tickets (mostly for agents).
    -   `POST /tickets`: Create a ticket (client or agent).
    -   `GET /tickets/{id}`: Get details.
    -   `PATCH /tickets/{id}`: Update status/priority.
    -   `POST /tickets/{id}/messages`: Add a reply.
-   **Dashboard**:
    -   `GET /stats/dashboard`: Aggregated metrics.
    -   `GET /stats/activity`: Recent activity feed.

## Verification Plan
### Manual Verification
-   I will use a linting tool or visual inspection to ensure the YAML is valid.
-   I will verify that all frontend features implemented so far have a corresponding API endpoint.
