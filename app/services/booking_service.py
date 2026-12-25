import threading
from decimal import Decimal
from uuid import uuid4
from datetime import datetime, timedelta, timezone

from app.core.enums import BookingStatus, ShowStatus, TicketStatus, SeatState
from app.services.showtime_service import ShowtimeService
from app.services.ticket_service import TicketService
from app.services.payment_service import PaymentService
from app.models.booking import Booking


class BookingService:
    HOLD_MINUTES = 5

    def __init__(self, showtime_service: ShowtimeService, ticket_service: TicketService):
        self.bookings = {}            # booking_id -> Booking
        self.booking_seats = {}       # booking_id -> list[ShowSeat]
        self.booking_payments = {}    # booking_id -> Payment
        self._lock = threading.Lock()  # guards seat state mutations for concurrency safety

        self.showtime_service = showtime_service
        self.ticket_service = ticket_service

    def create_booking(self, user_id, show_time_id, show_seat_ids):
        """Create a booking and lock seats. Payment is initiated separately via initiate_payment_for_booking()."""
        showtime = self.showtime_service.get_showtime(show_time_id)
        if showtime is None:
            raise ValueError("Invalid showtime ID")
        if not showtime.get_is_active():
            raise ValueError("Showtime is deactivated and cannot be booked")
        if showtime.status != ShowStatus.SCHEDULED:
            raise ValueError("Showtime is not scheduled")

        selected_seats = []
        with self._lock:
            # Optimistic concurrency: re-check state and bump version atomically under lock.
            for seat_id in show_seat_ids:
                seat = self.showtime_service.get_show_seat(show_time_id, seat_id)
                if seat is None:
                    raise ValueError(f"Seat {seat_id} does not exist for this showtime")
                if not seat.get_is_active():
                    raise ValueError(f"Seat {seat_id} is deactivated and cannot be booked")
                if seat.state != SeatState.FREE:
                    raise ValueError(f"Seat {seat_id} is not available")
                selected_seats.append(seat)

            total_amount = sum((seat.price for seat in selected_seats), Decimal(0))

            # Lock seats optimistically by bumping the version and flipping to LOCKED.
            for seat in selected_seats:
                seat.version += 1
                seat.state = SeatState.LOCKED

        booking = Booking(
            booking_id=str(uuid4()),
            user_id=user_id,
            showtime_id=show_time_id,
            status=BookingStatus.LOCKED,
            hold_expires_at=datetime.now(timezone.utc) + timedelta(minutes=self.HOLD_MINUTES),
            total_amount=total_amount,
            created_at=datetime.now(timezone.utc),
        )

        self.bookings[booking.booking_id] = booking
        self.booking_seats[booking.booking_id] = selected_seats

        return booking

    def initiate_payment_for_booking(self, booking_id, payment_service: PaymentService):
        """Initiate payment for an existing LOCKED booking. Separated from booking creation."""
        booking = self.bookings.get(booking_id)
        if booking is None:
            raise ValueError("Invalid booking ID")
        if booking.status != BookingStatus.LOCKED:
            raise ValueError("Booking is not in LOCKED state")

        payment_result = payment_service.initiate_payment(booking.total_amount)
        transaction_id = payment_result.get("transaction_id") if isinstance(payment_result, dict) else None
        from app.models.payment import Payment
        from app.core.enums import PaymentStatus
        payment = Payment(
            payment_id=str(uuid4()),
            booking_id=booking.booking_id,
            amount=booking.total_amount,
            payment_method="gateway",
            status=PaymentStatus.PENDING,
            transaction_id=transaction_id,
            created_at=datetime.now(timezone.utc),
        )
        self.booking_payments[booking_id] = payment
        return payment

    def confirm_booking(self, booking_id, payment_service: PaymentService):
        booking = self.bookings.get(booking_id)
        if booking is None:
            raise ValueError("Invalid booking ID")

        # Expire holds that have passed their deadline.
        if datetime.now(timezone.utc) >= booking.hold_expires_at:
            self.release_seats(booking_id)
            booking.expire()
            return False

        payment = self.booking_payments.get(booking_id)
        if payment is None or not payment.transaction_id:
            raise ValueError("No payment initiated for this booking")

        if not payment_service.verify_payment(payment.transaction_id):
            # FR8: failed payment must not leave seats locked.
            self.release_seats(booking_id)
            booking.expire()
            return False

        if not booking.confirm():
            return False

        selected_seats = self.booking_seats.get(booking_id, [])
        for seat in selected_seats:
            seat.state = SeatState.SOLD

        self.ticket_service.generate_tickets(booking_id, selected_seats)
        return True

    def release_seats(self, booking_id):
        for seat in self.booking_seats.get(booking_id, []):
            if seat.state == SeatState.LOCKED:
                seat.state = SeatState.FREE

    def cancel_booking(self, booking_id):
        booking = self.bookings.get(booking_id)
        if booking is None:
            return False

        if not booking.cancel():
            return False

        # Release held seats and cancel tickets.
        for seat in self.booking_seats.get(booking_id, []):
            seat.state = SeatState.FREE

        self.ticket_service.cancel_tickets(booking_id)
        return True
