from polyfactory import Require
from polyfactory.factories.pydantic_factory import ModelFactory
from src.main.api.models.credit_account_request import CreditAccountRequest


class CreditAccountRequestFactory(ModelFactory[CreditAccountRequest]):
    accountId = Require()

    @classmethod
    def amount(cls) -> int:
        return cls.__random__.randint(5000, 15000)

    @classmethod
    def termMonths(cls) -> int:
        return cls.__random__.randint(1, 12)
