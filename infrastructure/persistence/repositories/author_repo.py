from typing import Unpack

from sqlalchemy import and_, select
from sqlalchemy.orm import Session

from domain.entities.author.author import Author
from domain.entities.author.specifications import AuthorSpecifications
from domain.entities.author.value_objects.author_id import AuthorId
from domain.entities.author.value_objects.author_name import AuthorName
from domain.ports.repositories.author_repo import AuthorRepository
from infrastructure.persistence.sqlalchemy.models.author import AUTHOR_TABLE
from infrastructure.persistence.translators.author import AuthorTranslator


class SqlAlchemyAuthorRepositoryImpl(AuthorRepository):
    def __init__(self, session: Session) -> None:
        self.__session = session


    def add(self, author: Author) -> AuthorId:
        """Добавление автора."""
        self.__session.add(author)

    def update(self, author: Author) -> None:
        """Обновление автора."""
        self.__session.merge(author)
        self.__session.flush()

    def soft_delete(self, author: Author) -> None:
        """Скрытие автора."""
        self.__session.delete(author)

    def hard_delete(self, author: Author) -> None:
        """Удаление автора."""
        self.__session.delete(author)

    def find(
        self, **specifications: Unpack[AuthorSpecifications]
    ) -> Author | None:
        """Поиск автора."""
        translator = AuthorTranslator(specifications)
        conditions = translator.specifications_mapping()

        query = select(Author).where(and_(*conditions))
        return(self.__session.execute(query)).scalar_one_or_none()

    def with_author_name(self, first_name: AuthorName, last_name: AuthorName) -> Author | None:
        """Поиск автора по полному имени."""
        query = select(Author).where(
            and_(
                AUTHOR_TABLE.c.first_name == first_name,
                AUTHOR_TABLE.c.last_name == last_name
            )
        )
        return (self.__session.execute(query)).scalar_one_or_none()

    def with_author_id(self, author_id: AuthorId) -> Author | None:
        """Поиск автора по идентификатору."""
        query = select(Author).where(AUTHOR_TABLE.c.author_id == author_id)
        return (self.__session.execute(query)).scalar_one_or_none()

    def all(self) -> list[Author]:
        """Получение всех авторов."""
        query = select(Author)
        return (self.__session.execute(query)).scalars().all()

