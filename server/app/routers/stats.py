from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.service.ticket_service import TicketService

router = APIRouter(prefix="/stats", tags=["stats"])

class DashboardStats(BaseModel):
    total_tickets: int
    pending_tickets: int
    resolved_tickets: int
    avg_response_time_minutes: float

class ActivityItem(BaseModel):
    id: str
    type: str # ticket_created, ticket_updated, comment_added
    description: str
    timestamp: datetime
    metadata: Optional[dict] = None

@router.get("/dashboard", response_model=DashboardStats)
async def get_dashboard_stats(db: AsyncSession = Depends(get_db)):
    service = TicketService(db)
    return await service.get_dashboard_stats()

@router.get("/activity", response_model=List[ActivityItem])
async def get_activity(db: AsyncSession = Depends(get_db)):
    service = TicketService(db)
    return await service.get_recent_activity()
