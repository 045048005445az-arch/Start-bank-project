import allure

from src.main.api.models.transfer_request import TransferRequest
from src.main.api.requesters.crud_requester import CrudRequester
from src.main.api.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.requesters.endpoint import Endpoint


class TransferSteps:
    @staticmethod
    def transfer_account_valid(username: str, password: str, transfer_request: TransferRequest):
        with allure.step(
                f"Transfer {transfer_request.amount} from account {transfer_request.fromAccountId} to account {transfer_request.toAccountId}"):
            response = ValidateCrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_TRANSFER_REQUEST,
                response_spec=ResponseSpecs.response_ok
            ).post(transfer_request)
        return response

    @staticmethod
    def transfer_with_insufficient_funds(username: str, password: str, transfer_request: TransferRequest):
        with allure.step(
                f"Attempt to transfer {transfer_request.amount} from account {transfer_request.fromAccountId} with insufficient funds"):
            response = CrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_TRANSFER_REQUEST,
                response_spec=ResponseSpecs.response_unprocessable_entity
            ).post(transfer_request)
        return response

    @staticmethod
    def transfer_unauthorized(transfer_request: TransferRequest):
        with allure.step(
                f"Attempt to transfer {transfer_request.amount} from account {transfer_request.fromAccountId} to account {transfer_request.toAccountId} without authorization"):
            response = CrudRequester(
                request_spec=RequestSpecs.base_headers(),
                endpoint=Endpoint.ACCOUNT_TRANSFER_REQUEST,
                response_spec=ResponseSpecs.response_unauthorized
            ).post(transfer_request)
        return response

    @staticmethod
    def transfer_account_invalid(username: str, password: str, transfer_request: TransferRequest):
        with allure.step(
                f"Attempt to transfer invalid amount {transfer_request.amount} from account {transfer_request.fromAccountId} to account {transfer_request.toAccountId}"):
            response = CrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_TRANSFER_REQUEST,
                response_spec=ResponseSpecs.response_bad_request
            ).post(transfer_request)
        return response

    @staticmethod
    def transfer_as_admin(transfer_request: TransferRequest):
        with allure.step(
                f"Attempt to transfer {transfer_request.amount} from account {transfer_request.fromAccountId} as admin"):
            response = CrudRequester(
                request_spec=RequestSpecs.authorization_headers("admin", "123456"),
                endpoint=Endpoint.ACCOUNT_TRANSFER_REQUEST,
                response_spec=ResponseSpecs.response_forbidden
            ).post(transfer_request)
        return response

    @staticmethod
    def transfer_to_nonexistent_account(username: str, password: str, transfer_request: TransferRequest):
        with allure.step(
                f"Attempt to transfer {transfer_request.amount} from account {transfer_request.fromAccountId} to nonexistent account {transfer_request.toAccountId}"):
            response = CrudRequester(
                request_spec=RequestSpecs.authorization_headers(username, password),
                endpoint=Endpoint.ACCOUNT_TRANSFER_REQUEST,
                response_spec=ResponseSpecs.response_not_found
            ).post(transfer_request)
        return response
