import requests
from src.main.api.config import Config
from src.main.api.requesters.http_requester import HttpRequester
from src.main.api.models.base_models import BaseModel
from src.main.reporting.attachments import attach_http_details


class CrudRequester(HttpRequester):
    def post(self, model: BaseModel | None = None):
        body = model.model_dump(mode="json") if model is not None else ""

        response = requests.post(
            url=f"{Config.fetch("base_url")}{self.endpoint.url}",
            headers=self.request_spec,
            json=body,
        )
        attach_http_details(response)

        self.response_spec(response)

        return response

    def delete(self, params: int | None = None):
        response = requests.delete(
            url=f"{Config.fetch("base_url")}{self.endpoint.url}/{params}",
            headers=self.request_spec,
        )
        attach_http_details(response)
        self.response_spec(response)

        return response
