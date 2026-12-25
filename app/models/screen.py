from dataclasses import dataclass

from app.core.enums import ResourceStatus

@dataclass
class Screen:
    screen_id: int
    name: str
    capacity: int
    theater_id: int
    status: ResourceStatus = ResourceStatus.ACTIVE

    def get_screen_id(self):
        return self.screen_id

    def get_name(self):
        return self.name

    def get_capacity(self):
        return self.capacity

    def get_theater_id(self):
        return self.theater_id

    def get_status(self):
        return self.status
    def get_is_active(self):
        return self.status == ResourceStatus.ACTIVE
    def deactivate(self):
        self.status = ResourceStatus.INACTIVE
    def activate(self):
        self.status = ResourceStatus.ACTIVE


@dataclass
class seat:
    seat_id: int
    row: str
    seat_number: int
    category: str
    status: ResourceStatus = ResourceStatus.ACTIVE

    def get_seat_id(self):
        return self.seat_id
    def get_row(self):
        return self.row
    def get_seat_number(self):
        return self.seat_number
    def get_category(self):
        return self.category
    def get_status(self):
        return self.status
    def get_is_active(self):
        return self.status == ResourceStatus.ACTIVE
    def deactivate(self):
        self.status = ResourceStatus.INACTIVE
    def activate(self):
        self.status = ResourceStatus.ACTIVE
