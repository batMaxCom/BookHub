from abc import ABC, abstractmethod
from datetime import datetime

from domain.entities.author.author import Author
from domain.entities.author.value_objects.author_name import AuthorName


class AuthorFactory(ABC):
    @abstractmethod
    def create_author(
            self,
            first_name: AuthorName,
            last_name: AuthorName,
            biography: str,
            author_photo_url: str,
            date_of_birth: datetime,
            country: str
    ) -> Author: ...

