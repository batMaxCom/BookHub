from dataclasses import dataclass
from domain.entities.book.const import errors as text
from domain.common.domain_error import DomainError, DomainErrorType
from domain.common.value_objects.base import ValueObject


@dataclass(frozen=True, slots=True)
class AgeRestriction(ValueObject):
    value: str  # или enum: "0+", "6+", "12+", "16+", "18+"

    def _validate(self):
        valid_restrictions = {"0+", "6+", "12+", "16+", "18+"}
        if self.value not in valid_restrictions:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.INVALID_AGE_RESTRICTION
            )