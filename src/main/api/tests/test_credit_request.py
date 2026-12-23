import pytest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.steps.user_steps import UserSteps
from src.main.api.generators.credit_request_factory import CreditAccountRequestFactory
from src.main.api.constans.error_messages import ErrorMessages
from src.main.db.steps.credit_steps import CreditDbSteps


@pytest.mark.api
class TestCreditRequest:
    @pytest.mark.parametrize(
        "create_user",
        ["ROLE_CREDIT_SECRET"],
        indirect=True
    )
    def test_credit_request(self, create_user: CreateUserRequest,
                            account_create: CreateAccountResponse, credit_db_steps: CreditDbSteps):
        credit_account = CreditAccountRequestFactory.build(accountId=account_create.id, termMonths=12)

        credit_request_response = UserSteps.credit_request_valid(create_user.username, create_user.password,
                                                                 credit_account)
        assert credit_request_response.balance == credit_account.amount, \
            f"Expected credit balance {credit_account.amount}, got {credit_request_response.balance}"
        credit_balance = credit_db_steps.get_credit_account_balance(credit_account.accountId)
        assert credit_balance == -credit_account.amount, \
            f"Expected database credit balance {-credit_account.amount}, got {credit_balance}"

    @pytest.mark.parametrize(
        "amount",
        [
            4999,
            15001
        ]
    )
    @pytest.mark.parametrize(
        "create_user",
        ["ROLE_CREDIT_SECRET"],
        indirect=True
    )
    def test_credit_request_with_invalid_credit_amount(self, amount: int, create_user: CreateUserRequest,
                                                       account_create: CreateAccountResponse):
        credit_account = CreditAccountRequest(accountId=account_create.id, amount=amount, termMonths=12)

        response = UserSteps.credit_request_invalid(create_user.username, create_user.password, credit_account)

        assert response.json()["error"] == ErrorMessages.INVALID_CREDIT_REQUEST, \
            (f"Expected error '{ErrorMessages.INVALID_CREDIT_REQUEST}', "
             f"got '{response.json()['error']}'")

    @pytest.mark.parametrize(
        "create_user",
        ["ROLE_USER"],
        indirect=True
    )
    def test_regular_user_cannot_request_credit(self, create_user: CreateUserRequest,
                                                account_create: CreateAccountResponse):
        credit_account = CreditAccountRequestFactory.build(accountId=account_create.id, termMonths=12)

        response = UserSteps.credit_request_with_role_user(create_user.username, create_user.password,
                                                           credit_account)

        assert response.status_code == 403, f"Expected status-code 403, actual {response.status_code}"

    @pytest.mark.parametrize(
        "create_user",
        ["ROLE_CREDIT_SECRET"],
        indirect=True
    )
    def test_credit_request_with_present_credit(self, create_user: CreateUserRequest,
                                                account_create: CreateAccountResponse):
        credit_account = CreditAccountRequestFactory.build(accountId=account_create.id, termMonths=12)

        UserSteps.credit_request_valid(create_user.username, create_user.password,
                                       credit_account)
        response = UserSteps.credit_request_with_present_credit(create_user.username, create_user.password,
                                                                credit_account)

        assert response.json()["error"] == ErrorMessages.USER_ALREADY_HAS_ACTIVE_CREDIT, \
            f"Expected error '{ErrorMessages.USER_ALREADY_HAS_ACTIVE_CREDIT}', got '{response.json()['error']}'"

    @pytest.mark.parametrize(
        "create_user",
        ["ROLE_CREDIT_SECRET"],
        indirect=True
    )
    def test_credit_request_with_unknown_id(self, create_user: CreateUserRequest):
        credit_account = CreditAccountRequestFactory.build(accountId=9999, termMonths=12)

        response = UserSteps.credit_request_nonexistent_account(create_user.username, create_user.password,
                                                                credit_account)

        assert response.status_code == 404, f"Expected status-code 404, actual {response.status_code}"
