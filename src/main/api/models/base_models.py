from pydantic import ConfigDict


from pydantic import BaseModel as BM


class BaseModel(BM):
    model_config = ConfigDict(strict=True)
