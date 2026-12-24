import pytest

from src.main.api.constans.error_messages import ErrorMessages
from src.main.api.models.create_user_request import CreateUserRequest

from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.steps.user_steps import UserSteps
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.generators.transfer_account_factory import TransferAccountFactory
from src.main.db.steps.transaction import TransferDbSteps


@pytest.mark.api
class TestAccountTransfer:
    def test_account_transfer(self, create_user: CreateUserRequest,
                              funded_accounts: tuple[DepositAccountResponse, CreateAccountResponse],
                              transfer_db_steps: TransferDbSteps):
        funded_account, empty_account = funded_accounts

        amount = TransferAccountFactory.transfer(funded_account.balance)

        transfer_request = TransferAccountFactory.build(fromAccountId=funded_account.id, toAccountId=empty_account.id,
                                                        amount=amount)

        transfer_response = UserSteps.transfer_account_valid(create_user.username, create_user.password,
                                                             transfer_request)

        assert transfer_response.fromAccountId == transfer_request.fromAccountId, \
            f"Expected source account ID {transfer_request.fromAccountId}, got {transfer_response.fromAccountId}"

        assert transfer_response.toAccountId == transfer_request.toAccountId, \
            f"Expected destination account ID {transfer_request.toAccountId}, got {transfer_response.toAccountId}"

        assert (transfer_response.fromAccountIdBalance == funded_account.balance - transfer_request.amount), \
            f"Verify that the sender's balance after the transfer matches the expected remaining balance"

        assert transfer_db_steps.get_transaction_amount(transfer_request.fromAccountId,
                                                        transfer_request.toAccountId) == transfer_request.amount, \
            (f"Expect in field balance in DB {transfer_request.amount},"
             f" got:{transfer_db_steps.get_transaction_amount(transfer_request.fromAccountId,
                                                              transfer_request.toAccountId)}")

    @pytest.mark.parametrize(
        "amount",
        [
            499,
            10001
        ]
    )
    def test_transfer_account_with_invalid_amount(self, amount, create_user: CreateUserRequest,
                                                  funded_accounts: tuple[DepositAccountResponse, CreateAccountResponse]
                                                  ):
        first, second = funded_accounts

        transfer_request = TransferRequest(fromAccountId=first.id, toAccountId=second.id, amount=amount)

        response = UserSteps.transfer_account_invalid(create_user.username, create_user.password, transfer_request)

        assert response.json()["error"] == ErrorMessages.INVALID_TRANSFER, \
            (f"Expected error {ErrorMessages.INVALID_TRANSFER},"
             f"actual{response.json()["error"]}")

    def test_transfer_with_insufficient_funds(self, create_user: CreateUserRequest,
                                              funded_accounts: tuple[DepositAccountResponse, CreateAccountResponse]):
        funded_account, empty_account = funded_accounts

        transfer_request = TransferAccountFactory.build(fromAccountId=funded_account.id, toAccountId=empty_account.id,
                                                        amount=10000)
        transfer_response = UserSteps.transfer_with_insufficient_funds(create_user.username, create_user.password,
                                                                       transfer_request)

        assert transfer_response.json()["error"] == ErrorMessages.INSUFFICIENT_TRANSFER.format(
            funded_account.balance, transfer_request.amount), \
            f"Expected error message {ErrorMessages.INSUFFICIENT_TRANSFER}, got {transfer_response.json()["error"]} "

    def test_transfer_unauthorized(self, funded_accounts: tuple[DepositAccountResponse, CreateAccountResponse]):
        funded_account, empty_account = funded_accounts

        amount = TransferAccountFactory.transfer(funded_account.balance)

        transfer_request = TransferAccountFactory.build(fromAccountId=funded_account.id, toAccountId=empty_account.id,
                                                        amount=amount)
        transfer_response = UserSteps.transfer_unauthorized(transfer_request)

        assert transfer_response.json()["message"] == ErrorMessages.TRANSFER_UNAUTHORIZED, \
            f"Expected error message {ErrorMessages.TRANSFER_UNAUTHORIZED}, got {transfer_response.json()['message']}"

    def test_admin_cannot_transfer(self, funded_accounts: tuple[DepositAccountResponse, CreateAccountResponse]):
        funded_account, empty_account = funded_accounts

        amount = TransferAccountFactory.transfer(funded_account.balance)

        transfer_request = TransferAccountFactory.build(fromAccountId=funded_account.id, toAccountId=empty_account.id,
                                                        amount=amount)
        transfer_response = UserSteps.transfer_as_admin(transfer_request)

        assert transfer_response.json()["error"] == ErrorMessages.ADMINS_CANNOT_TRANSFER, \
            f"Expected error message {ErrorMessages.ADMINS_CANNOT_TRANSFER},"
        f"got:{transfer_response.json()["error"]}"

    def test_transfer_to_nonexistent_account(self, create_user: CreateUserRequest,
                                             funded_accounts: tuple[DepositAccountResponse, CreateAccountResponse]):
        funded_account, empty_account = funded_accounts

        amount = TransferAccountFactory.transfer(funded_account.balance)

        transfer_request = TransferAccountFactory.build(fromAccountId=funded_account.id, toAccountId=9999,
                                                        amount=amount)

        transfer_response = UserSteps.transfer_to_nonexistent_account(create_user.username, create_user.password,
                                                                      transfer_request)
        assert transfer_response.json()["error"] == ErrorMessages.TRANSFER_ACCOUNT_NOT_FOUND.format(
            transfer_request.toAccountId), \
            f"Expected error message{ErrorMessages.TRANSFER_ACCOUNT_NOT_FOUND}, got{transfer_response.json()["error"]}"
