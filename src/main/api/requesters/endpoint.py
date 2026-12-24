from dataclasses import dataclass
from enum import Enum
from src.main.api.models.base_models import BaseModel
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.credit_account_response import CreditAccountResponse
from src.main.api.models.delete_user_response import DeleteUserResponse
from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.models.repay_credit_response import RepayCreditResponse
from src.main.api.models.transfer_response import TransferResponse


@dataclass
class EndpointConfigurstion:
    url: str
    response_model: type[BaseModel] | None = None


class Endpoint(EndpointConfigurstion, Enum):
    ADMIN_CREATE_USER = ("/admin/create", CreateUserResponse)
    ACCOUNT_CREATE = ("/account/create", CreateAccountResponse)
    ACCOUNT_DEPOSIT = ("/account/deposit", DepositAccountResponse)
    ACCOUNT_CREDIT_REQUEST = ("/credit/request", CreditAccountResponse)
    ACCOUNT_CREDIT_REPAY = ("/credit/repay", RepayCreditResponse)
    ACCOUNT_TRANSFER_REQUEST = ("/account/transfer", TransferResponse)
    ADMIN_DELETE_USER = ("/admin/users", DeleteUserResponse)
