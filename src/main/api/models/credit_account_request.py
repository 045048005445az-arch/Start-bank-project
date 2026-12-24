from pydantic import BaseModel


class CreditAccountRequest(BaseModel):
    accountId: int
    amount: int
    termMonths: int
