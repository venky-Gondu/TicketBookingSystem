from datetime import datetime, timezone
from app.core.enums import TicketStatus
from app.models.ticket import Ticket
from uuid import uuid4


class TicketService:
    def __init__(self):
        self.tickets = {}  # ticket_id -> Ticket

    def generate_tickets(self, booking_id, show_seats):
        tickets = []
        for show_seat in show_seats:
            ticket_id = str(uuid4())
            ticket = Ticket(
                ticket_id=ticket_id,
                ticket_number=ticket_id,
                booking_id=booking_id,
                show_seat_id=show_seat.show_seat_id,
                status=TicketStatus.ACTIVE,
                issued_at=datetime.now(timezone.utc),
            )
            self.tickets[ticket.ticket_id] = ticket
            tickets.append(ticket)
        return tickets

    def cancel_tickets(self, booking_id):
        for ticket in self.tickets.values():
            if ticket.booking_id == booking_id:
                ticket.status = TicketStatus.CANCELLED

    def validate_ticket(self, ticket_id):
        ticket = self.tickets.get(ticket_id)
        if ticket is None:
            return False
        return ticket.status == TicketStatus.ACTIVE
