from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from app.core.enums import SeatState, ShowStatus


@dataclass
class Showtime:
    showtime_id: int
    movie_id: int
    screen_id: int
    show_date: str
    start_time: str
    end_time: str
    price: Decimal
    status: ShowStatus
    is_active: bool = True

    def get_showtime_id(self):
        return self.showtime_id
    def get_movie_id(self):
        return self.movie_id
    def get_screen_id(self):
        return self.screen_id
    def get_show_date(self):
        return self.show_date
    def get_start_time(self):
        return self.start_time
    def get_end_time(self):
        return self.end_time
    def get_price(self):
        return self.price
    def get_status(self):
        return self.status
    def get_is_active(self):
        return self.is_active
    def deactivate(self):
        self.is_active = False


@dataclass
class ShowSeat:
    show_seat_id: str
    showtime_id: str
    seat_id: str
    state: SeatState
    price: Decimal
    version: int = 0
    is_active: bool = True

    def get_is_active(self):
        return self.is_active
    def deactivate(self):
        self.is_active = False
    def activate(self):
        self.is_active = True
