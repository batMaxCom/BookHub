import dataclasses

from domain.entities.book.value_objects.age_restriction import AgeRestriction
from domain.entities.book.value_objects.book_id import BookId
from domain.entities.book.value_objects.book_title import BookTitle
from domain.entities.book.value_objects.isbn import ISBN
from domain.entities.book.value_objects.language import Language
from domain.entities.book.value_objects.price import Price


@dataclasses.dataclass(frozen=True, slots=True)
class Book:
    id: BookId
    isbn: ISBN
    title: BookTitle #  Название
    language: Language #  Язык
    page_count: int #  Количество страниц
    cover_type: str  #  Тип обложки
    publication_year: int #  Год издания
    print_run: int #  Тираж
    age_restriction: AgeRestriction #  Возрастное ограничение
    description: str #  Описание
    cover_image_url: str #  Ссылка на изображение обложки
    excerpt: str #  Отрывок
    purchase_price: Price #  Закупочная цена
    retail_price: Price # Розничная цена
    stock_quantity: int #  Количество на складе