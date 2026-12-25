from enum import Enum


class SeatState(Enum):
    FREE = "FREE"
    LOCKED = "LOCKED"
    SOLD = "SOLD"


class BookingStatus(Enum):
    REQUESTED = "REQUESTED"
    LOCKED = "LOCKED"
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"
    EXPIRED = "EXPIRED"


class PaymentStatus(Enum):
    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    REFUNDED = "REFUNDED"


class TicketStatus(Enum):
    ACTIVE = "ACTIVE"
    CANCELLED = "CANCELLED"
    USED = "USED"


class ShowStatus(Enum):
    SCHEDULED = "SCHEDULED"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"


class ResourceStatus(Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"