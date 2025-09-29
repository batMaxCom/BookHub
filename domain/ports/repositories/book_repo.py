from abc import ABC, abstractmethod
from typing import Unpack

from domain.entities.book.book import Book
from domain.entities.book.specifications import BookSpecifications
from domain.entities.book.value_objects.book_id import BookId


class BookRepository(ABC):

    @abstractmethod
    async def add(self, book: Book) -> BookId: ...

    @abstractmethod
    async def update(self, book: Book) -> None: ...

    @abstractmethod
    async def soft_delete(self, book: Book) -> None: ...

    @abstractmethod
    async def hard_delete(self, book: Book) -> None: ...

    @abstractmethod
    async def find(
        self, **specifications: Unpack[BookSpecifications]
    ) -> Book | None: ...
