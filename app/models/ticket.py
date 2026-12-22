from dataclasses import dataclass
import datetime

from app.core.enums import TicketStatus

@dataclass
class Ticket:
    ticket_id: str
    ticket_number: str
    booking_id: str
    show_seat_id: str
    status: TicketStatus
    issued_at: datetime

    def get_ticket_id(self):
        return self.ticket_id
    def get_ticket_number(self):
        return self.ticket_number
    def get_booking_id(self):
        return self.booking_id
    def get_show_seat_id(self):
        return self.show_seat_id
    def get_ticket_status(self):
        return self.status
    def get_issued_at(self):
        return self.issued_at