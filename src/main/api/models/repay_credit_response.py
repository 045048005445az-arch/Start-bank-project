from pydantic import BaseModel


class RepayCreditResponse(BaseModel):
    creditId: int
    amountDeposited: int
