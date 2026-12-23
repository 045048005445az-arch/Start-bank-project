from pydantic import BaseModel


class CreditAccountResponse(BaseModel):
    id: int
    amount: int
    termMonths: int
    balance: int
    creditId: int
