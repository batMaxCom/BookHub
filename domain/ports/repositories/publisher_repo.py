from abc import ABC, abstractmethod
from typing import Unpack

from domain.entities.publisher.publisher import Publisher
from domain.entities.publisher.specifications import PublisherSpecifications
from domain.entities.publisher.value_objects.publisher_id import PublisherId


class PublisherRepository(ABC):

    @abstractmethod
    async def add(self, publisher: Publisher) -> PublisherId: ...

    @abstractmethod
    async def update(self, publisher: Publisher) -> None: ...

    @abstractmethod
    async def soft_delete(self, publisher: Publisher) -> None: ...

    @abstractmethod
    async def hard_delete(self, publisher: Publisher) -> None: ...

    @abstractmethod
    async def find(
        self, **specifications: Unpack[PublisherSpecifications]
    ) -> Publisher | None: ...
