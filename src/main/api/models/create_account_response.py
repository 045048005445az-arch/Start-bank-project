from src.main.api.models.base_models import BaseModel


class CreateAccountResponse(BaseModel):
    id: int
    number: str
    balance: int
