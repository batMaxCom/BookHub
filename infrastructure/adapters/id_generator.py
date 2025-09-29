import itertools

from typing import cast


from application.ports.id_generator import IdGenerator
from domain.entities.author.value_objects.author_id import AuthorId
from infrastructure.ports.author_checker import AuthorChecker


class IdGeneratorImpl(IdGenerator):
    """Реализация генератора уникальных идентификаторов."""

    def __init__(
        self,
        author_checker: AuthorChecker
    ) -> None:
        self.__author_checker = author_checker
        self.__author_id_counter: itertools.count | None = None


    def generate_author_id(self) -> AuthorId:
        if self.__author_id_counter is None:
            self.__initialize_org_id_generator()
        counter = cast("itertools.count", self.__author_id_counter)
        return AuthorId(next(counter))

    def __initialize_org_id_generator(self) -> None:
        """Инициализация генератора ID автора."""
        check_start_id = self.__author_checker.last_id()
        start = check_start_id + 1 if check_start_id else 1
        self.__author_id_counter = itertools.count(start=start)
