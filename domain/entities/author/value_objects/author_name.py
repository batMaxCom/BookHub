import re
from dataclasses import dataclass

from domain.entities.author.const import validate_pattern
from domain.common.domain_error import DomainError, DomainErrorType
from domain.common.value_objects.base import ValueObject

from domain.entities.author.const import errors as text


@dataclass(frozen=True, slots=True)
class AuthorName(ValueObject):
    value: str

    def _validate(self):
        if len(self.value.strip()) == 0:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.EMPTY_AUTHOR_NAME
            )
        if len(self.value) > validate_pattern.MAX_LENGTH:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.TOO_LONG_AUTHOR_NAME
            )
        if len(self.value) < validate_pattern.MIN_LENGTH:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.TOO_SHORT_AUTHOR_NAME
            )
        if not re.match(validate_pattern.NAME_PATTERN, self.value):
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.WRONG_AUTHOR_NAME_FORMAT
            )