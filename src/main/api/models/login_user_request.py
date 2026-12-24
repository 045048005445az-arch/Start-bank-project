from src.main.api.models.base_models import BaseModel


class LoginUserRequest(BaseModel):
    username: str
    password: str
