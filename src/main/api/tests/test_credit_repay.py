import pytest

from src.main.api.constans.error_messages import ErrorMessages
from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.models.credit_account_response import CreditAccountResponse
from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.steps.user_steps import UserSteps
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.db.steps.credit_steps import CreditDbSteps


@pytest.mark.api
class TestCreditRepay:
    @pytest.mark.parametrize(
        "create_user",
        ["ROLE_CREDIT_SECRET"],
        indirect=True
    )
    def test_credit_repay_request(self, create_user: CreateUserRequest,
                                  account_create: CreateAccountResponse, credit_request: CreditAccountResponse,
                                  credit_db_steps: CreditDbSteps):
        credit_repay_request = RepayCreditRequest(creditId=credit_request.creditId, accountId=account_create.id,
                                                  amount=credit_request.amount)
        credit_repay_response = UserSteps.repay_credit_valid(create_user.username, create_user.password,
                                                             credit_repay_request)

        assert credit_repay_response.amountDeposited == credit_repay_request.amount, \
            f"Expected repayment amount {credit_repay_request.amount}, got {credit_repay_response.amountDeposited}"
        assert credit_repay_response.creditId == credit_repay_request.creditId, \
            f"Expected response credit ID {credit_repay_request.creditId}, got {credit_repay_response.creditId}"
        credit_balance = credit_db_steps.get_credit_account_balance(account_create.id)
        assert credit_balance == 0, f"Expected database credit balance 0 after repayment, got {credit_balance}"

    @pytest.mark.parametrize("credit_amount, repay_amount, expected_error",
                             [
                                 (6000, 5000, ErrorMessages.INSUFFICIENT_CREDIT_REPAY),
                                 (6000, 7000, ErrorMessages.INSUFFICIENT_FUNDS),
                             ]
                             )
    @pytest.mark.parametrize(
        "create_user",
        ["ROLE_CREDIT_SECRET"],
        indirect=True
    )
    def test_invalid_credit_repay(self, credit_amount, repay_amount,
                                  create_user: CreateUserRequest,
                                  account_create: CreateAccountResponse, expected_error
                                  ):
        credit_account = CreditAccountRequest(
            accountId=account_create.id,
            amount=credit_amount,
            termMonths=12
        )

        credit_request = UserSteps.credit_request_valid(
            create_user.username,
            create_user.password,
            credit_account
        )

        credit_repay = RepayCreditRequest(creditId=credit_request.creditId, accountId=account_create.id,
                                          amount=repay_amount)
        response = UserSteps.repay_credit_invalid(
            create_user.username,
            create_user.password,
            credit_repay
        )
        assert response.json()["error"].startswith(expected_error), \
            (f"Expected an error starting with '{expected_error}', "
             f"got '{response.json()['error']}'")

    @pytest.mark.parametrize(
        ("create_user", "create_another_user"),
        [("ROLE_CREDIT_SECRET", "ROLE_CREDIT_SECRET")],
        indirect=True
    )
    def test_user_cannot_repay_another_users_credit(self, create_user: CreateUserRequest,
                                                    create_another_user: CreateUserRequest,
                                                    account_create: CreateAccountResponse,
                                                    credit_request: CreditAccountResponse,
                                                    credit_db_steps: CreditDbSteps):
        credit_repay = RepayCreditRequest(creditId=credit_request.creditId, accountId=account_create.id,
                                          amount=credit_request.amount)
        balance_before = credit_db_steps.get_credit_account_balance(account_create.id)
        response = UserSteps.repay_credit_unavailable(create_another_user.username,
                                                      create_another_user.password,
                                                      credit_repay)
        balance_after = credit_db_steps.get_credit_account_balance(account_create.id)
        assert balance_after == balance_before, \
            f"Expected credit balance to remain {balance_before}, got {balance_after}"
        assert response.status_code == 404, f"Expected status code 404, got {response.status_code}"

    @pytest.mark.parametrize(
        "create_user",
        ["ROLE_CREDIT_SECRET"],
        indirect=True
    )
    def test_credit_repay_request_with_unknown_id(self, create_user: CreateUserRequest,
                                                  account_create: CreateAccountResponse,
                                                  credit_request: CreditAccountResponse):
        credit_repay = RepayCreditRequest(creditId=9999, accountId=account_create.id,
                                          amount=credit_request.amount)
        credit_repay_response = UserSteps.repay_credit_with_unknown_id(create_user.username, create_user.password,
                                                                       credit_repay)

        assert credit_repay_response.status_code == 404, f"Expected status code 404, got {credit_repay_response.status_code}"
