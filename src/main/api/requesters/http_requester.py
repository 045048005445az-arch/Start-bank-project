from typing import Callable
from src.main.api.requesters.endpoint import Endpoint


class HttpRequester:
    def __init__(self, request_spec: dict[str, str], endpoint: Endpoint, response_spec: Callable):
        self.request_spec = request_spec
        self.endpoint = endpoint
        self.response_spec = response_spec
