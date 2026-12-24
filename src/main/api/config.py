from configparser import ConfigParser
from importlib.resources import files


class Config:
    _instance = None

    def __new__(cls):
        settings = cls._read_ini()
        if cls._instance is None:
            instance = super().__new__(cls)
            cls._instance = instance
            instance.settings = settings
        return cls._instance

    @staticmethod
    def _read_ini():
        config_file = files("src.main") / "resources" / "config.ini"
        settings = ConfigParser()

        with config_file.open("r", encoding="utf-8-sig") as file:
            settings.read_file(file)

        return settings

    @classmethod
    def fetch(cls, key: str) -> str:
        config = cls()
        return config.settings["api"][key]
