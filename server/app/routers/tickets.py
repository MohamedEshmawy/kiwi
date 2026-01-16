from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.service.ticket_service import TicketService
from app.routers.auth import get_current_user_obj
from app import models

router = APIRouter(prefix="/tickets", tags=["tickets"])

# Pydantic Models
class User(BaseModel):
    id: str
    email: str
    name: str
    role: str
    class Config:
        from_attributes = True

class Ticket(BaseModel):
    id: str
    subject: str
    description: Optional[str] = None
    status: str
    priority: str
    requester: User
    assignee: Optional[User] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    class Config:
        from_attributes = True

class TicketCreate(BaseModel):
    subject: str
    description: str
    priority: str

class TicketUpdate(BaseModel):
    status: Optional[str] = None
    priority: Optional[str] = None
    assignee_id: Optional[str] = None

class TicketMessage(BaseModel):
    id: str
    ticket_id: str
    author: User
    content: str
    is_internal: bool
    created_at: datetime
    class Config:
        from_attributes = True

class MessageCreate(BaseModel):
    content: str
    is_internal: bool = False

@router.get("/", response_model=List[Ticket])
async def list_tickets(status: Optional[str] = None, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user_obj)):
    # TODO: Filter by current_user logic if needed (e.g. client only sees own tickets)
    service = TicketService(db)
    return await service.get_tickets(status)

@router.post("/", response_model=Ticket, status_code=201)
async def create_ticket(ticket_in: TicketCreate, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user_obj)):
    service = TicketService(db)
    try:
        return await service.create_ticket(ticket_in.subject, ticket_in.description, ticket_in.priority, current_user.email)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{id}", response_model=Ticket)
async def get_ticket(id: str, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user_obj)):
    service = TicketService(db)
    ticket = await service.get_ticket(id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket

@router.patch("/{id}", response_model=Ticket)
async def update_ticket(id: str, ticket_in: TicketUpdate, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user_obj)):
    service = TicketService(db)
    updates = ticket_in.model_dump(exclude_unset=True)
    ticket = await service.update_ticket(id, updates)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket

@router.get("/{id}/messages", response_model=List[TicketMessage])
async def get_messages(id: str, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user_obj)):
    service = TicketService(db)
    messages = await service.get_messages(id)
    if messages is None:
         raise HTTPException(status_code=404, detail="Ticket not found")
    return messages

@router.post("/{id}/messages", response_model=TicketMessage)
async def create_message(id: str, message_in: MessageCreate, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(get_current_user_obj)):
    service = TicketService(db)
    try:
        return await service.add_reply(id, message_in.content, message_in.is_internal, current_user.email)
    except ValueError as e:
         raise HTTPException(status_code=400, detail=str(e))
