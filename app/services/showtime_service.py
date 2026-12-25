from app.core.enums import SeatState
from app.models.screen import seat
from app.models.showtime import ShowSeat


class ShowtimeService:
    def __init__(self):
        self.showtimes = {}
        self.show_seats = {}  # showtime_id -> {seat_id: ShowSeat}

    def get_showtime(self, showtime_id):
        return self.showtimes.get(showtime_id, None)

    def add_showtime(self, showtime):
        self.showtimes[showtime.showtime_id] = showtime

    def initialize_show_seats(self, showtime_id, screen_seats, base_price):
        """Create a ShowSeat row for every physical seat in the screen for this showtime."""
        show_seats = {}
        for s in screen_seats:
            show_seat_id = f"{showtime_id}-{s.seat_id}"
            show_seats[s.seat_id] = ShowSeat(
                show_seat_id=show_seat_id,
                showtime_id=str(showtime_id),
                seat_id=str(s.seat_id),
                state=SeatState.FREE,
                price=base_price,
                version=0,
                is_active=s.get_is_active(),
            )
        self.show_seats[showtime_id] = show_seats

    def get_available_seats(self, showtime_id):
        show_seats = self.show_seats.get(showtime_id, {})
        return [seat for seat in show_seats.values() if seat.state == SeatState.FREE and seat.get_is_active()]

    def get_show_seat(self, showtime_id, seat_id):
        show_seats = self.show_seats.get(showtime_id, {})
        return show_seats.get(seat_id, None)
