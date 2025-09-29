import re
from dataclasses import dataclass
from domain.entities.book.const import errors as text
from domain.common.domain_error import DomainError, DomainErrorType
from domain.entities.book.const import validate_pattern
from domain.common.value_objects.base import ValueObject


@dataclass(frozen=True, slots=True)
class BookTitle(ValueObject):
    value: str

    def _validate(self):
        if len(self.value.strip()) == 0:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.EMPTY_BOOK_TITTLE
            )
        if len(self.value) > validate_pattern.MAX_LENGTH:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.TOO_LONG_BOOK_TITTLE
            )
        if len(self.value) < validate_pattern.MIN_LENGTH:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.TOO_SHORT_BOOK_TITLE
            )
        if not re.match(validate_pattern.BOOK_TITLE, self.value):
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.WRONG_BOOK_TITLE_FORMAT,
            )
