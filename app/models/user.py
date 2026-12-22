from dataclasses import dataclass

@dataclass
class User:
    user_id: int
    username: str
    email: str
    phone: str

    def get_user_id(self):
        return self.user_id
    def get_username(self):
        return self.username
    def get_email(self):
        return self.email
    def get_phone(self):
        return self.phone

    



    