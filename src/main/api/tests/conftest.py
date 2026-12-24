import pytest
from collections.abc import Generator
from typing import Iterator
from sqlalchemy.engine import Engine, Connection

from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.credit_account_response import CreditAccountResponse
from src.main.api.steps.admin_steps import AdminSteps
from src.main.api.steps.user_steps import UserSteps
from src.main.db.connections import create_db_engine
from src.main.db.steps.credit_steps import CreditDbSteps
from src.main.db.steps.transaction import TransferDbSteps
from src.main.api.generators.credit_request_factory import CreditAccountRequestFactory
from src.main.api.generators.deposit_account_factory import DepositAccountRequestFactory
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.generators.create_user_factory import CreateUserRequestFactory
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.deposit_account_response import DepositAccountResponse


@pytest.fixture
def create_user(request) -> Generator[CreateUserRequest, None, None]:
    role = getattr(request, "param", "ROLE_USER")
    user_request = CreateUserRequestFactory.build(role=role)
    user_response = AdminSteps.valid_create_user(user_request)
    yield user_request
    AdminSteps.delete_user(user_response.id)


@pytest.fixture
def create_another_user(request) -> Generator[tuple[CreateUserRequest, CreateUserResponse], None, None]:
    role = getattr(request, "param", "ROLE_USER")
    user_request = CreateUserRequestFactory.build(role=role)
    user_response = AdminSteps.valid_create_user(user_request)
    yield user_request, user_response
    AdminSteps.delete_user(user_response.id)


@pytest.fixture
def account_create(create_user: CreateUserRequest) -> CreateAccountResponse:
    response = UserSteps.valid_create_account(create_user.username, create_user.password)
    return response


@pytest.fixture
def credit_request(account_create: CreateAccountResponse, create_user: CreateUserRequest) -> CreditAccountResponse:
    credit_account = CreditAccountRequestFactory.build(accountId=account_create.id)

    credit_response = UserSteps.credit_request_valid(create_user.username, create_user.password,
                                                     credit_account)
    return credit_response


@pytest.fixture
def create_two_accounts(create_user: CreateUserRequest) -> tuple[CreateAccountResponse, CreateAccountResponse]:
    # creating bank account 1
    create_account_response_1 = UserSteps.valid_create_account(create_user.username, create_user.password)

    # creating bank account 2
    create_account_response_2 = UserSteps.valid_create_account(create_user.username, create_user.password)
    return create_account_response_1, create_account_response_2


@pytest.fixture
def funded_accounts(create_two_accounts: tuple[CreateAccountResponse, CreateAccountResponse],
                    create_user: CreateUserRequest) -> tuple[DepositAccountResponse, CreateAccountResponse]:
    account_1, account_2 = create_two_accounts
    deposit_request = DepositAccountRequestFactory.build(accountId=account_1.id)
    deposit_response = UserSteps.deposit_account_valid(create_user.username, create_user.password, deposit_request)
    return deposit_response, account_2


@pytest.fixture(scope="session")
def db_engine() -> Iterator[Engine]:
    engine = create_db_engine()
    try:
        yield engine
    finally:
        engine.dispose()


@pytest.fixture
def db_connection(db_engine: Engine) -> Iterator[Connection]:
    with db_engine.connect() as connection:
        yield connection


@pytest.fixture
def credit_db_steps(db_connection: Connection) -> CreditDbSteps:
    return CreditDbSteps(db_connection)


@pytest.fixture
def transfer_db_steps(db_connection: Connection) -> TransferDbSteps:
    return TransferDbSteps(db_connection)
