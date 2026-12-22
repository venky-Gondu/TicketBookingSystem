from dataclasses import dataclass
@dataclass
class Theater:
    theater_id: int
    name: str
    address: str
    city: str 
    
    def get_theater_id(self):
        return self.theater_id 
    def get_name(self):
        return self.name
    def get_location(self):
        return self.address
    def get_city(self):
        return self.city

