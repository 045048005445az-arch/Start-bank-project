from pydantic import BaseModel


class RepayCreditRequest(BaseModel):
    creditId: int
    accountId: int
    amount: int
