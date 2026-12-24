from src.main.db.steps.base import BaseDbSteps
from sqlalchemy import select
from src.main.db.models.credit import Credit


class CreditDbSteps(BaseDbSteps):
    def get_credit_account_balance(self, account_id: int) -> float:
        query = select(Credit.balance).where(Credit.account_id == account_id)
        return self.fetch_one_value(query)
