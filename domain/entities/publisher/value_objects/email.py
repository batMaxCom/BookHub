import re
from dataclasses import dataclass

from domain.common.domain_error import DomainError, DomainErrorType
from domain.common.value_objects.base import ValueObject
from domain.entities.publisher.const import validate_pattern
from domain.entities.publisher.const import errors as text


@dataclass(frozen=True, slots=True)
class Email(ValueObject):
    value: str

    def _validate(self):
        if len(self.value.strip()) == 0:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.EMPTY_EMAIL
            )
        if len(self.value) > validate_pattern.MAX_LENGTH:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.TOO_LONG_EMAIL
            )
        if not re.match(validate_pattern.EMAIL_PATTERN, self.value):
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.WRONG_EMAIL_FORMAT
            )