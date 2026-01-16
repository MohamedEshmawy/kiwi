from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload
from app import models

class TicketRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all(self, status: Optional[str] = None) -> List[models.Ticket]:
        query = select(models.Ticket).options(
            selectinload(models.Ticket.requester),
            selectinload(models.Ticket.assignee)
        )
        if status:
            query = query.where(models.Ticket.status == status)
        
        result = await self.session.execute(query)
        return result.scalars().all()

    async def get_by_id(self, ticket_id: str) -> models.Ticket | None:
        query = select(models.Ticket).where(models.Ticket.id == ticket_id).options(
            selectinload(models.Ticket.requester),
            selectinload(models.Ticket.assignee)
        )
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def create(self, ticket: models.Ticket) -> models.Ticket:
        self.session.add(ticket)
        await self.session.commit()
        await self.session.refresh(ticket)
        # Re-fetch to load relationships
        return await self.get_by_id(ticket.id) # type: ignore

    async def update(self, ticket: models.Ticket) -> models.Ticket:
        await self.session.commit()
        await self.session.refresh(ticket)
        return ticket

    async def count_total(self) -> int:
        return await self.session.scalar(select(func.count()).select_from(models.Ticket)) or 0

    async def count_by_status(self, statuses: List[str]) -> int:
        return await self.session.scalar(select(func.count()).select_from(models.Ticket).where(models.Ticket.status.in_(statuses))) or 0

    async def get_recent(self, limit: int = 5) -> List[models.Ticket]:
        query = select(models.Ticket).order_by(models.Ticket.created_at.desc()).limit(limit)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def get_messages(self, ticket_id: str) -> List[models.TicketMessage]:
        query = select(models.TicketMessage).where(models.TicketMessage.ticket_id == ticket_id).options(
            selectinload(models.TicketMessage.author)
        ).order_by(models.TicketMessage.created_at)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def create_message(self, message: models.TicketMessage) -> models.TicketMessage:
        self.session.add(message)
        await self.session.commit()
        await self.session.refresh(message)
        
        # Load author for returning
        query = select(models.TicketMessage).where(models.TicketMessage.id == message.id).options(
            selectinload(models.TicketMessage.author)
        )
        result = await self.session.execute(query)
        return result.scalar_one()
