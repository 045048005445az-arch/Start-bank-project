import allure

from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.requesters.endpoint import Endpoint


class DepositSteps:
    @staticmethod
    def deposit_account_valid(username: str, password: str, deposit_request: DepositAccountRequest):
        with allure.step(
                f"Deposit {deposit_request.amount} into bank account {deposit_request.accountId}"):
            response = ValidateCrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_DEPOSIT,
                response_spec=ResponseSpecs.response_ok
            ).post(deposit_request)
        return response

