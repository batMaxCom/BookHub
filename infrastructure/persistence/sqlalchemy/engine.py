from contextlib import contextmanager
from typing import Generator

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import sessionmaker, Session

from infrastructure.persistence.sqlalchemy.config import PostgresConfig


def build_engine(config: PostgresConfig) -> Generator[Engine, None, None]:
    """Создание синхронного движка для PostgreSQL."""
    engine = create_engine(config.uri)
    yield engine
    engine.dispose()


def build_session_maker(engine: Engine) -> sessionmaker[Session]:
    """Создание фабрики сессий."""
    return sessionmaker(bind=engine, expire_on_commit=False)


def connect_session(
    session_maker: sessionmaker[Session],
) -> Generator[Session, None, None]:
    """Создание подключения к PostgreSQL."""
    with session_maker() as session:
        yield session


@contextmanager
def session_usage() -> Generator[Session, None, None]:
    """Использование сессии с автоматическим управлением транзакциями."""
    config = PostgresConfig.from_env()

    for engine in build_engine(config):
        session_maker = build_session_maker(engine)
        with session_maker() as session:
            try:
                yield session
                session.commit()
            except Exception:
                session.rollback()
                raise
            finally:
                session.close()