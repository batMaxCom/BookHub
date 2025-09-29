from abc import ABC, abstractmethod

from domain.entities.author.value_objects.author_id import AuthorId


class IdGenerator(ABC):
    @abstractmethod
    def generate_author_id(self) -> AuthorId: ...
