from dataclasses import dataclass

from domain.common.domain_error import DomainError, DomainErrorType
from domain.common.value_objects.base import ValueObject
from domain.entities.book.const import errors as error_text


@dataclass(frozen=True, slots=True)
class ISBN(ValueObject):
    value: str

    def _validate(self) -> None:
        if not len(self.value) in [10, 13] and self.value.replace("-", "").isdigit():
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=error_text.INVALID_ISBN
            )