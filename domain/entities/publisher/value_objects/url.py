import re
from dataclasses import dataclass

from domain.common.domain_error import DomainError, DomainErrorType
from domain.common.value_objects.base import ValueObject
from domain.entities.publisher.const import validate_pattern
from domain.entities.publisher.const import errors as text


@dataclass(frozen=True, slots=True)
class URL(ValueObject):
    value: str

    def _validate(self):
        # URL может быть пустым (не у всех издателей есть сайт)
        if not self.value.strip():
            return  # Пустой URL допустим

        if len(self.value) > validate_pattern.MAX_LENGTH:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.TOO_LONG_URL
            )
        if not re.match(validate_pattern.URL_PATTERN, self.value):
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.WRONG_URL_FORMAT
            )