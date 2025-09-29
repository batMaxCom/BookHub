from typing import TypedDict

from domain.entities.book.value_objects.book_id import BookId


class BookSpecifications(TypedDict, total=False):
    """Фильтры поиска книг"""
    book_id: BookId