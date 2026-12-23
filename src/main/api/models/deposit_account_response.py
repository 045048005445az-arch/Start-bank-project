from src.main.api.models.base_models import BaseModel


class DepositAccountResponse(BaseModel):
    id: int
    balance: float
