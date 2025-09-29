from typing import TypedDict

from domain.entities.publisher.value_objects.publisher_id import PublisherId


class PublisherSpecifications(TypedDict, total=False):
    """Фильтры поиска издательства"""
    publisher_id: PublisherId