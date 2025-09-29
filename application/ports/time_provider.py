from abc import ABC, abstractmethod
from datetime import datetime


class TimeProvider(ABC):
    @abstractmethod
    def current_time(self) -> datetime: ...

    @abstractmethod
    def current_timestamp(self) -> str: ...

    @abstractmethod
    def current_epoch_unix_timestamp(self) -> int: ...
