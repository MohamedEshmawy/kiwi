from typing import List, Optional, Dict
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from app.repository.ticket import TicketRepository
from app.repository.user import UserRepository
from app import models

class TicketService:
    def __init__(self, session: AsyncSession):
        self.ticket_repo = TicketRepository(session)
        self.user_repo = UserRepository(session)

    async def create_ticket(self, subject: str, description: str, priority: str, requester_email: str) -> models.Ticket:
        requester = await self.user_repo.get_by_email(requester_email)
        if not requester:
            raise ValueError(f"Requester with email {requester_email} not found")

        ticket = models.Ticket(
            subject=subject,
            description=description,
            priority=priority,
            requester_id=requester.id,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        return await self.ticket_repo.create(ticket)

    async def get_tickets(self, status: Optional[str] = None) -> List[models.Ticket]:
        return await self.ticket_repo.get_all(status)

    async def get_ticket(self, ticket_id: str) -> models.Ticket | None:
        return await self.ticket_repo.get_by_id(ticket_id)

    async def update_ticket(self, ticket_id: str, updates: Dict) -> models.Ticket | None:
        ticket = await self.ticket_repo.get_by_id(ticket_id)
        if not ticket:
            return None

        if "status" in updates and updates["status"]:
            ticket.status = updates["status"]
        if "priority" in updates and updates["priority"]:
            ticket.priority = updates["priority"]
        if "assignee_id" in updates and updates["assignee_id"]:
            ticket.assignee_id = updates["assignee_id"]

        ticket.updated_at = datetime.utcnow()
        return await self.ticket_repo.update(ticket)

    async def get_messages(self, ticket_id: str) -> List[models.TicketMessage]:
        ticket = await self.ticket_repo.get_by_id(ticket_id)
        if not ticket:
             return None # Or raise exception
        return await self.ticket_repo.get_messages(ticket_id)

    async def add_reply(self, ticket_id: str, content: str, is_internal: bool, author_email: str) -> models.TicketMessage:
        author = await self.user_repo.get_by_email(author_email)
        if not author:
             raise ValueError("Author not found")
        
        message = models.TicketMessage(
            ticket_id=ticket_id,
            author_id=author.id,
            content=content,
            is_internal=is_internal,
            created_at=datetime.utcnow()
        )
        return await self.ticket_repo.create_message(message)

    async def get_dashboard_stats(self) -> Dict:
        total = await self.ticket_repo.count_total()
        pending = await self.ticket_repo.count_by_status(["Open", "InProgress"])
        resolved = await self.ticket_repo.count_by_status(["Resolved"])
        
        return {
            "total_tickets": total,
            "pending_tickets": pending,
            "resolved_tickets": resolved,
            "avg_response_time_minutes": 120.5 # Still placeholder logic
        }

    async def get_recent_activity(self) -> List[Dict]:
        recent_tickets = await self.ticket_repo.get_recent(5)
        activities = []
        for t in recent_tickets:
            activities.append({
                "id": f"act-{t.id}",
                "type": "ticket_created",
                "description": f"Ticket '{t.subject}' was created",
                "timestamp": t.created_at,
                "metadata": {"ticket_id": t.id}
            })
        return activities
