
# Enhanced Navigation and Ticket Flow

The user wants the navigation panel to be minimizable and tickets to be clickable. The sidebar code suggests minimization is already implemented, so I will verify it. The main work is adding the ticket detail view.

## User Review Required
None.

## Proposed Changes
### Routing
#### [MODIFY] [client/src/router/index.ts](file:///home/gebz/projects/kiwi/client/src/router/index.ts)
-   Add dynamic route `:path/requests/:id` (mapped to `TicketDetailView.vue`).

### Views
#### [NEW] [client/src/views/TicketDetailView.vue](file:///home/gebz/projects/kiwi/client/src/views/TicketDetailView.vue)
-   Display ticket details (Mocked for now based on ID).
-   Show status, priority, description, and a conversation history placeholder.
-   Include a "Back to Requests" button.

#### [MODIFY] [client/src/views/RequestsView.vue](file:///home/gebz/projects/kiwi/client/src/views/RequestsView.vue)
-   Add `@click` handler to table rows to navigate to the ticket detail page.
-   Add cursor-pointer style to rows.

## Verification Plan
### Manual Verification
-   Click a ticket in the table -> Should navigate to `/app/requests/T-1024`.
-   Verify "Back" button works.
-   Check Sidebar toggle button again to ensure it minimizes to icons.
