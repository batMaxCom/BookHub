from abc import ABC, abstractmethod
from typing import Unpack

from domain.entities.author.author import Author
from domain.entities.author.specifications import AuthorSpecifications
from domain.entities.author.value_objects.author_id import AuthorId
from domain.entities.author.value_objects.author_name import AuthorName


class AuthorRepository(ABC):

    @abstractmethod
    def add(self, author: Author) -> AuthorId: ...

    @abstractmethod
    def update(self, author: Author) -> None: ...

    @abstractmethod
    def soft_delete(self, author: Author) -> None: ...

    @abstractmethod
    def hard_delete(self, author: Author) -> None: ...

    @abstractmethod
    def find(
        self, **specifications: Unpack[AuthorSpecifications]
    ) -> Author | None: ...

    @abstractmethod
    def with_author_name(self, first_name: AuthorName, last_name: AuthorName) -> Author | None: ...

    @abstractmethod
    def with_author_id(self, author_id: AuthorId) -> Author | None: ...

    @abstractmethod
    def all(self) -> list[Author]: ...
