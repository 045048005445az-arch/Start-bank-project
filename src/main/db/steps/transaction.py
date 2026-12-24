from src.main.db.models.transaction import Transaction
from src.main.db.steps.base import BaseDbSteps
from sqlalchemy import select


class TransferDbSteps(BaseDbSteps):
    def get_transaction_amount(self, account_id_1: int, account_id_2: int) -> float:
        query = select(Transaction.amount).where(Transaction.from_account_id == account_id_1,
                                                 Transaction.to_account_id == account_id_2)
        return self.fetch_one_value(query)
