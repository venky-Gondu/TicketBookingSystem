from dataclasses import dataclass
from datetime import date

@dataclass
class Movie:
    movie_id: int
    title: str
    duration: int
    genre: str
    language: str
    release_date: date

    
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
