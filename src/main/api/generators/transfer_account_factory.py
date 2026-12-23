from polyfactory import Require
from polyfactory.factories.pydantic_factory import ModelFactory
from src.main.api.models.transfer_request import TransferRequest


class TransferAccountFactory(ModelFactory[TransferRequest]):
    fromAccountId = Require()
    toAccountId = Require()

    @classmethod
    def transfer(cls, balance) -> float:
        return float(cls.__random__.randint(500, int(min(balance, 10000))))
