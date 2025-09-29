from typing import cast

from sqlalchemy import func, select
from sqlalchemy.orm import sessionmaker, Session

from infrastructure.persistence.sqlalchemy.models.author import AUTHOR_TABLE
from infrastructure.ports.author_checker import AuthorChecker


class AuthorCheckerImpl(AuthorChecker):
    def __init__(self, session: Session) -> None:
        self.__session = session

    def last_id(self) -> int | None:
        """Получение последнего идентификатора автора."""
        query = select(func.max(AUTHOR_TABLE.c.author_id))
        return cast("int | None", (self.__session.execute(query)).scalar())
