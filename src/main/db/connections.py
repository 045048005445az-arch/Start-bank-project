from sqlalchemy import create_engine
from sqlalchemy.engine import Engine


def create_db_engine() -> Engine:
    return create_engine(
        "postgresql+psycopg2://symfony:password@localhost:5432/symfony_db",
    )
