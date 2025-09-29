from typing import TypedDict

from domain.entities.author.value_objects.author_id import AuthorId


class AuthorSpecifications(TypedDict, total=False):
    """Фильтры поиска автора"""
    author_id: AuthorId
    hidden: bool