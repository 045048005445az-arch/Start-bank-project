import allure

from src.main.api.requesters.crud_requester import CrudRequester
from src.main.api.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.requesters.endpoint import Endpoint
from src.main.api.models.repay_credit_request import RepayCreditRequest


class CreditsRepaymentSteps:
    @staticmethod
    def repay_credit_valid(username: str, password: str, credit_repay: RepayCreditRequest):
        with allure.step(
                f"Repay credit {credit_repay.creditId} from bank account {credit_repay.accountId} with amount {credit_repay.amount}"):
            response = ValidateCrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_CREDIT_REPAY,
                response_spec=ResponseSpecs.response_ok
            ).post(credit_repay)
        return response

    @staticmethod
    def repay_credit_unavailable(username: str, password: str, credit_repay: RepayCreditRequest):
        with allure.step(
                f"Attempt to repay credit {credit_repay.creditId} without access from bank account {credit_repay.accountId}"):
            response = CrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_CREDIT_REPAY,
                response_spec=ResponseSpecs.response_not_found
            ).post(credit_repay)
        return response

    @staticmethod
    def repay_credit_invalid(username: str, password: str, credit_repay: RepayCreditRequest):
        with allure.step(
                f"Attempt to repay credit {credit_repay.creditId} with invalid amount {credit_repay.amount}"):
            response = CrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_CREDIT_REPAY,
                response_spec=ResponseSpecs.response_unprocessable_entity
            ).post(credit_repay)
        return response

    @staticmethod
    def repay_credit_with_unknown_id(username: str, password: str, credit_repay: RepayCreditRequest):
        with allure.step(
                f"Attempt to repay nonexistent credit {credit_repay.creditId}"):
            response = CrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_CREDIT_REPAY,
                response_spec=ResponseSpecs.response_not_found
            ).post(credit_repay)
        return response
