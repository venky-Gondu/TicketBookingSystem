from dataclasses import dataclass
from datetime import date

from app.core.enums import ResourceStatus


@dataclass
class Movie:
    movie_id: int
    title: str
    description: str
    duration: int
    genre: str
    language: str
    release_date: date
    status: ResourceStatus = ResourceStatus.ACTIVE

    def get_movie_id(self):
        return self.movie_id
    def get_title(self):
        return self.title
    def get_duration(self):
        return self.duration
    def get_genre(self):
        return self.genre
    def get_language(self):
        return self.language
    def get_release_date(self):
        return self.release_date
    def get_status(self):
        return self.status
    def get_is_active(self):
        return self.status == ResourceStatus.ACTIVE
    def deactivate(self):
        self.status = ResourceStatus.INACTIVE
    def activate(self):
        self.status = ResourceStatus.ACTIVE
