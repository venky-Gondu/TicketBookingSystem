from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal

from app.core.enums import PaymentStatus

@dataclass
class Payment:
    payment_id: str
    booking_id: str
    amount: Decimal
    payment_method: str
    status: PaymentStatus
    transaction_id: str | None
    created_at: datetime

    def get_payment_id(self):
        return self.payment_id
    def get_booking_id(self):
        return self.booking_id
    def get_amount(self):
        return self.amount
    def get_payment_method(self):
        return self.payment_method
    def get_status(self):
        return self.status
    def get_created_at(self):
        return self.created_at
    def get_transaction_id(self):
        return self.transaction_id
