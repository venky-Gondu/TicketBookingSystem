from dataclasses import dataclass

from app.core.enums import ResourceStatus


@dataclass
class User:
    user_id: int
    username: str
    password:str
    email: str
    phone: str
    status: ResourceStatus = ResourceStatus.ACTIVE

    def get_user_id(self):
        return self.user_id
    def get_username(self):
        return self.username
    def get_password(self):
        return self.password
    def get_email(self):
        return self.email
    def get_phone(self):
        return self.phone
    def get_status(self):
        return self.status
    def get_is_active(self):
        return self.status == ResourceStatus.ACTIVE
    def deactivate(self):
        self.status = ResourceStatus.INACTIVE
    def activate(self):
        self.status = ResourceStatus.ACTIVE
