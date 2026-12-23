import allure

from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.requesters.crud_requester import CrudRequester
from src.main.api.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.requesters.endpoint import Endpoint


class CreditRequestSteps:
    @staticmethod
    def credit_request_valid(username: str, password: str, credit_account: CreditAccountRequest):
        with allure.step(
                f"Request a credit of {credit_account.amount} for bank account {credit_account.accountId}"):
            response = ValidateCrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_CREDIT_REQUEST,
                response_spec=ResponseSpecs.response_created
            ).post(credit_account)
        return response

    @staticmethod
    def credit_request_invalid(username: str, password: str, credit_account: CreditAccountRequest):
        with allure.step(
                f"Attempt to request an invalid credit amount {credit_account.amount} for bank account {credit_account.accountId}"):
            response = CrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_CREDIT_REQUEST,
                response_spec=ResponseSpecs.response_bad_request
            ).post(credit_account)
        return response

    @staticmethod
    def credit_request_with_role_user(username: str, password: str, credit_account: CreditAccountRequest):
        with allure.step(
                f"Attempt to request a credit for bank account {credit_account.accountId} as a regular user"):
            response = CrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_CREDIT_REQUEST,
                response_spec=ResponseSpecs.response_forbidden
            ).post(credit_account)
        return response

    @staticmethod
    def credit_request_with_present_credit(username: str, password: str, credit_account: CreditAccountRequest):
        with allure.step(
                f"Attempt to request another credit for bank account {credit_account.accountId}"):
            response = CrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_CREDIT_REQUEST,
                response_spec=ResponseSpecs.response_not_found
            ).post(credit_account)
        return response

    @staticmethod
    def credit_request_nonexistent_account(username: str, password: str, credit_account: CreditAccountRequest):
        with allure.step(
                f"Attempt to request a credit for nonexistent bank account {credit_account.accountId}"):
            response = CrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_CREDIT_REQUEST,
                response_spec=ResponseSpecs.response_not_found
            ).post(credit_account)
            return response
