from dataclasses import dataclass, field
from enum import Enum, auto
from domain.common.const import errors as text

class DomainErrorType(Enum):
    VALIDATION = auto()
    DOMAIN = auto()
    FORBIDDEN = auto()

@dataclass(frozen=True)
class DomainError(Exception):
    message: str = field(default=text.UNEXPECTED_DOMAIN_ERROR)
    type: DomainErrorType = field(default=DomainErrorType.DOMAIN)
