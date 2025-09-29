from collections.abc import Callable, Generator
from typing import Any, ClassVar

from sqlalchemy import ColumnElement

from domain.entities.author.specifications import AuthorSpecifications
from infrastructure.persistence.sqlalchemy.models.author import AUTHOR_TABLE


class AuthorTranslator:
    """ Класс для перевода спецификаций в условия SQLAlchemy """

    __CONDITION_MAP: ClassVar[dict[str, Callable[[Any], ColumnElement[bool]]]] = {
        "author_id": lambda value: AUTHOR_TABLE.c.author_id == value,
        "hidden": lambda value: AUTHOR_TABLE.c.hidden == value,
        "first_name": lambda value: AUTHOR_TABLE.c.first_name == value,
        "last_name": lambda value: AUTHOR_TABLE.c.last_name == value,
    }

    def __init__(self, specifications: AuthorSpecifications) -> None:
        self.__specifications = specifications

    def specifications_mapping(self) -> Generator[ColumnElement[bool], Any, None]:
        conditions = (
            self.__CONDITION_MAP[name_specification](value)
            for name_specification, value in self.__specifications.items()
        )
        return conditions
