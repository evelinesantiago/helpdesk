from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.tickets.models import TicketPriority, TicketStatus


class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=1)
    requester_email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    priority: TicketPriority = TicketPriority.MEDIUM


class TicketUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=200)
    description: str | None = None
    status: TicketStatus | None = None
    priority: TicketPriority | None = None


class TicketRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    status: TicketStatus
    priority: TicketPriority
    requester_email: str
    created_at: datetime
    updated_at: datetime
