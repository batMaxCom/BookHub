from dataclasses import dataclass
from decimal import Decimal

from domain.common.domain_error import DomainError, DomainErrorType
from domain.common.value_objects.base import ValueObject
from domain.entities.book.const import errors as error_text


@dataclass(frozen=True, slots=True)
class Price(ValueObject):
    value: Decimal

    def _validate(self) -> None:
        if self.value < 0:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=error_text.NEGATIVE_PRICE
            )