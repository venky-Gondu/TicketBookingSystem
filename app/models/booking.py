from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from app.core.enums import BookingStatus, TicketStatus


@dataclass
class Booking:
    booking_id: str
    user_id: str
    showtime_id: str
    status: BookingStatus
    hold_expires_at: datetime
    total_amount: Decimal
    created_at: datetime

    def confirm(self) -> bool:
        if self.status != BookingStatus.LOCKED:
            return False

        if datetime.now(timezone.utc) >= self.hold_expires_at:
            self.expire()
            return False

        self.status = BookingStatus.CONFIRMED
        return True

    def cancel(self) -> bool:
        if self.status != BookingStatus.CONFIRMED:
            return False

        self.status = BookingStatus.CANCELLED
        return True

    def expire(self) -> bool:
        if self.status != BookingStatus.LOCKED:
            return False

        self.status = BookingStatus.EXPIRED
        return True

