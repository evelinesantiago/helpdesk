from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.tickets import service
from app.tickets.models import Ticket, TicketStatus
from app.tickets.schemas import TicketCreate, TicketRead, TicketUpdate

router = APIRouter(prefix="/tickets", tags=["tickets"])


def _get_or_404(db: Session, ticket_id: int) -> Ticket:
    ticket = service.get_ticket(db, ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket não encontrado")
    return ticket


@router.post("", response_model=TicketRead, status_code=status.HTTP_201_CREATED)
def create_ticket(data: TicketCreate, db: Session = Depends(get_db)):
    return service.create_ticket(db, data)


@router.get("", response_model=list[TicketRead])
def list_tickets(status: TicketStatus | None = None, db: Session = Depends(get_db)):
    return service.list_tickets(db, status)


@router.get("/{ticket_id}", response_model=TicketRead)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    return _get_or_404(db, ticket_id)


@router.patch("/{ticket_id}", response_model=TicketRead)
def update_ticket(ticket_id: int, data: TicketUpdate, db: Session = Depends(get_db)):
    return service.update_ticket(db, _get_or_404(db, ticket_id), data)


@router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    service.delete_ticket(db, _get_or_404(db, ticket_id))
