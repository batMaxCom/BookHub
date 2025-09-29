import re
from dataclasses import dataclass

from domain.common.domain_error import DomainError, DomainErrorType
from domain.common.value_objects.base import ValueObject
from domain.entities.publisher.const import validate_pattern
from domain.entities.publisher.const import errors as text



@dataclass(frozen=True, slots=True)
class PhoneNumber(ValueObject):
    value: str

    def _validate(self):
        if len(self.value.strip()) == 0:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.EMPTY_PHONE_NUMBER
            )

        # Нормализуем номер для проверки (убираем лишние пробелы)
        normalized_phone = re.sub(r'\s+', ' ', self.value.strip())

        if not re.match(validate_pattern.PHONE_NUMBER_PATTERN, normalized_phone):
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.WRONG_PHONE_NUMBER_FORMAT
            )