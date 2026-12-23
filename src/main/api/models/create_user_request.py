from src.main.api.models.base_models import BaseModel


class CreateUserRequest(BaseModel):
    username: str
    password: str
    role: str
