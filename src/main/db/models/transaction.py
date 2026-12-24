from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey, Double, String
from src.main.db.models.base import Base


class Transaction(Base):
    __tablename__ = 'transaction'
    id: Mapped[int] = mapped_column(primary_key=True)
    to_account_id: Mapped[int | None] = mapped_column(ForeignKey("account.id"))
    from_account_id: Mapped[int | None] = mapped_column(ForeignKey("account.id"))
    credit_id: Mapped[int | None] = mapped_column(ForeignKey("credit.id"))
    amount: Mapped[float] = mapped_column(Double)
    transaction_type: Mapped[str] = mapped_column(String(20))
    created_at: Mapped[datetime]
