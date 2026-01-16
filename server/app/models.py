from sqlalchemy import Column, String, Integer, DateTime, Boolean, ForeignKey, Float
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from .database import Base

def generate_uuid():
    return str(uuid.uuid4())

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=generate_uuid)
    email = Column(String, unique=True, index=True)
    name = Column(String)
    role = Column(String) # admin, agent, client
    # simple password storage for demo - in prod use hashing
    password = Column(String) 

    tickets_requested = relationship("Ticket", back_populates="requester", foreign_keys="Ticket.requester_id")
    tickets_assigned = relationship("Ticket", back_populates="assignee", foreign_keys="Ticket.assignee_id")
    messages = relationship("TicketMessage", back_populates="author")

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(String, primary_key=True, default=lambda: f"T-{uuid.uuid4().hex[:4].upper()}")
    subject = Column(String)
    description = Column(String, nullable=True)
    status = Column(String, default="Open") # Open, InProgress, Resolved, Closed
    priority = Column(String, default="Medium") # Low, Medium, High, Critical
    
    requester_id = Column(String, ForeignKey("users.id"))
    requester = relationship("User", back_populates="tickets_requested", foreign_keys=[requester_id])

    assignee_id = Column(String, ForeignKey("users.id"), nullable=True)
    assignee = relationship("User", back_populates="tickets_assigned", foreign_keys=[assignee_id])

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    messages = relationship("TicketMessage", back_populates="ticket", cascade="all, delete-orphan")

class TicketMessage(Base):
    __tablename__ = "ticket_messages"

    id = Column(String, primary_key=True, default=generate_uuid)
    ticket_id = Column(String, ForeignKey("tickets.id"))
    ticket = relationship("Ticket", back_populates="messages")

    author_id = Column(String, ForeignKey("users.id"))
    author = relationship("User", back_populates="messages")

    content = Column(String)
    is_internal = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
