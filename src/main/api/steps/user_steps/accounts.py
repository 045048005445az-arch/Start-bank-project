import allure

from src.main.api.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.requesters.endpoint import Endpoint


class AccountSteps:
    @staticmethod
    @allure.step("Open new account for user {username}")
    def valid_create_account(username: str, password: str):
        response = ValidateCrudRequester(
            request_spec=RequestSpecs.authorization_headers(username, password),
            endpoint=Endpoint.ACCOUNT_CREATE,
            response_spec=ResponseSpecs.response_created
        ).post()
        return response

