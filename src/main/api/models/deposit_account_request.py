from src.main.api.models.base_models import BaseModel


class DepositAccountRequest(BaseModel):
    accountId: int
    amount: float
