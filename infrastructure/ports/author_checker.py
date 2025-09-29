from abc import abstractmethod, ABC


class AuthorChecker(ABC):
    @abstractmethod
    def last_id(self) -> int | None: ...