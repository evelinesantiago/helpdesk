"""Regras de negócio do domínio de tickets (sem depender de HTTP)."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.tickets.models import Ticket, TicketStatus
from app.tickets.schemas import TicketCreate, TicketUpdate


def create_ticket(db: Session, data: TicketCreate) -> Ticket:
    ticket = Ticket(**data.model_dump())
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


def list_tickets(db: Session, status: TicketStatus | None = None) -> list[Ticket]:
    query = select(Ticket).order_by(Ticket.created_at.desc(), Ticket.id.desc())
    if status is not None:
        query = query.where(Ticket.status == status)
    return list(db.scalars(query))


def get_ticket(db: Session, ticket_id: int) -> Ticket | None:
    return db.get(Ticket, ticket_id)


def update_ticket(db: Session, ticket: Ticket, data: TicketUpdate) -> Ticket:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(ticket, field, value)
    db.commit()
    db.refresh(ticket)
    return ticket


def delete_ticket(db: Session, ticket: Ticket) -> None:
    db.delete(ticket)
    db.commit()
