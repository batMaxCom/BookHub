from dataclasses import dataclass
import re

from domain.common.domain_error import DomainError, DomainErrorType
from domain.common.value_objects.base import ValueObject
from domain.entities.publisher.const import validate_pattern
from domain.entities.publisher.const import errors as text


@dataclass(frozen=True, slots=True)
class INN(ValueObject):
    value: str

    def _validate(self):
        if len(self.value.strip()) == 0:
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.EMPTY_INN
            )

        # Убираем все нецифровые символы для проверки
        clean_inn = re.sub(r'\D', '', self.value)

        if not re.match(validate_pattern.INN_PATTERN, clean_inn):
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.WRONG_INN_FORMAT
            )

        # Дополнительная проверка контрольной суммы для ИНН
        if not self._validate_inn_checksum(clean_inn):
            raise DomainError(
                type=DomainErrorType.VALIDATION,
                message=text.INVALID_INN_CHECKSUM
            )

    def _validate_inn_checksum(self, inn: str) -> bool:
        """Проверка контрольной суммы ИНН"""
        if len(inn) == 10:
            # Проверка для ИНН юридического лица
            coefficients = [2, 4, 10, 3, 5, 9, 4, 6, 8]
            checksum = sum(int(inn[i]) * coefficients[i] for i in range(9)) % 11 % 10
            return checksum == int(inn[9])
        elif len(inn) == 12:
            # Проверка для ИНН физического лица
            # Упрощенная проверка (можно реализовать полную)
            return True
        return False