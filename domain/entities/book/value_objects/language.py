from dataclasses import dataclass

from domain.entities.book.const import errors as text
from domain.common.domain_error import DomainError, DomainErrorType
from domain.common.value_objects.base import ValueObject


@dataclass(frozen=True, slots=True)
class Language(ValueObject):
    value: str  # "ru", "en", ...

    def _validate(self):
        if len(self.value) != 2:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.INVALID_LANGUAGE_CODE
            )