from requests import Response
from http import HTTPStatus


class ResponseSpecs:
    @staticmethod
    def response_ok(response: Response):
        assert response.status_code == HTTPStatus.OK, \
            f" Expected status code {HTTPStatus.OK}, server response {response.status_code} "

    @staticmethod
    def response_created(response: Response):
        assert response.status_code == HTTPStatus.CREATED, \
            f"Expected status code {HTTPStatus.CREATED}, server response {response.status_code} "

    @staticmethod
    def response_bad_request(response: Response):
        assert response.status_code == HTTPStatus.BAD_REQUEST, \
            f"Expected status code {HTTPStatus.BAD_REQUEST}, server response {response.status_code} "

    @staticmethod
    def response_conflict(response: Response):
        assert response.status_code == HTTPStatus.CONFLICT, \
            f"Expected status code {HTTPStatus.CONFLICT}, server response {response.status_code} "

    @staticmethod  #
    def response_unauthorized(response: Response):
        assert response.status_code == HTTPStatus.UNAUTHORIZED, \
            f"Expected status code {HTTPStatus.UNAUTHORIZED}, server response {response.status_code} "

    @staticmethod  #
    def response_forbidden(response: Response):
        assert response.status_code == HTTPStatus.FORBIDDEN, \
            f"Expected status code {HTTPStatus.FORBIDDEN}, server response {response.status_code} "

    @staticmethod
    def response_unprocessable_entity(response: Response):
        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, \
            f"Expected status code {HTTPStatus.UNPROCESSABLE_ENTITY}, server response {response.status_code} "

    @staticmethod
    def response_not_found(response: Response):
        assert response.status_code == HTTPStatus.NOT_FOUND, \
            f"Expected status code {HTTPStatus.NOT_FOUND}, server response {response.status_code} "

