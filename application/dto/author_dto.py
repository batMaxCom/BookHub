import dataclasses
from datetime import datetime

@dataclasses.dataclass(frozen=True, slots=True)
class AuthorCreateRequestDto:
    first_name: str
    last_name: str
    biography: str
    author_photo_url: str
    date_of_birth: datetime
    country: str

    def to_dict(self):
        return dataclasses.asdict(self)

@dataclasses.dataclass(frozen=True, slots=True)
class AuthorResponseDto(AuthorCreateRequestDto):
    id: int

@dataclasses.dataclass(frozen=True, slots=True)
class AuthorListRequestDto:
    items: list[AuthorResponseDto]