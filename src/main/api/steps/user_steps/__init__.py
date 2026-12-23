from .accounts import AccountSteps
from .credits_request import CreditRequestSteps
from .deposits import DepositSteps
from .transfers import TransferSteps
from .credits_repay import CreditsRepaymentSteps


class UserSteps(AccountSteps, DepositSteps, CreditRequestSteps, TransferSteps, CreditsRepaymentSteps):
    pass
