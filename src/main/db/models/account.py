from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey, Double
from src.main.db.models.base import Base


class Account(Base):
    __tablename__ = 'account'
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    number: Mapped[str] = mapped_column(String(7))
    balance: Mapped[float] = mapped_column(Double)
