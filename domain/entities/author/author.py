import dataclasses
from datetime import datetime

from domain.entities.author.value_objects.author_id import AuthorId
from domain.entities.author.value_objects.author_name import AuthorName


@dataclasses.dataclass
class Author:
    id: AuthorId
    first_name: AuthorName #  Имя
    last_name: AuthorName #  Фамилия
    biography: str #  Биография
    author_photo_url: str #  Ссылка на фото автора
    date_of_birth: datetime #  Дата рождения
    country: str #  Страна
    created_at: datetime
    updated_at: datetime

    @property
    def full_name(self):
        return f"{self.first_name.value.lower()}_{self.last_name.value.lower()}"

    def ensure_can_different_name(self, input_full_name): ...

    def edit(
            self,
            first_name: AuthorName,
            last_name: AuthorName,
            biography: str,
            author_photo_url: str,
            date_of_birth: datetime,
            country: str,
            updated_at: datetime
    ):
        self.change_first_name(first_name, updated_at)
        self.change_last_name(last_name, updated_at)
        self.change_biography(biography, updated_at)
        self.change_author_photo_url(author_photo_url, updated_at)
        self.change_date_of_birth(date_of_birth, updated_at)
        self.change_country(country, updated_at)

    def change_first_name(self, first_name: AuthorName, updated_at: datetime) -> None:
        if self.first_name.value == first_name.value:
            return
        self.first_name = first_name
        self.change_updated_at(updated_at)

    def change_last_name(self, last_name: AuthorName, updated_at: datetime) -> None:
        if self.last_name.value == last_name.value:
            return
        self.last_name = last_name
        self.change_updated_at(updated_at)

    def change_biography(self, biography: str, updated_at: datetime) -> None:
        if self.biography == biography:
            return
        self.biography = biography
        self.change_updated_at(updated_at)

    def change_author_photo_url(self, author_photo_url: str, updated_at: datetime) -> None:
        if self.author_photo_url == author_photo_url:
            return
        self.author_photo_url = author_photo_url
        self.change_updated_at(updated_at)

    def change_date_of_birth(self, date_of_birth: datetime, updated_at: datetime) -> None:
        if self.date_of_birth == date_of_birth:
            return
        self.date_of_birth = date_of_birth
        self.change_updated_at(updated_at)

    def change_country(self, country: str, updated_at: datetime) -> None:
        if self.country == country:
            return
        self.country = country
        self.change_updated_at(updated_at)

    def change_updated_at(self, updated_at: datetime) -> None:
        if self.updated_at == updated_at:
            return
        self.updated_at = updated_at
