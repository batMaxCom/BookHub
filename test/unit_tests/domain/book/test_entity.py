from decimal import Decimal

from domain.entities.book.book import Book
from domain.entities.book.value_objects.age_restriction import AgeRestriction
from domain.entities.book.value_objects.book_id import BookId
from domain.entities.book.value_objects.book_title import BookTitle
from domain.entities.book.value_objects.isbn import ISBN
from domain.entities.book.value_objects.language import Language
from domain.entities.book.value_objects.price import Price

class TestBook:

    def test_create_valid_book(self):
        book_id = BookId("id1")
        isbn = ISBN("978-3-16-148410-0")
        title = BookTitle("Python Programming")
        language = Language("en")
        age_restriction = AgeRestriction("12+")
        price = Price(Decimal("10.5"))

        book = Book(
            id=book_id,
            isbn=isbn,
            title=title,
            language=language,
            page_count=200,
            cover_type="Hardcover",
            publication_year=2023,
            print_run=1000,
            age_restriction=age_restriction,
            description="Introduction to Python programming.",
            cover_image_url="https://example.com/cover.jpg",
            excerpt="Sample excerpt from the book.",
            purchase_price=price,
            retail_price=price,
            stock_quantity=50
        )

        assert isinstance(book, Book)
        assert book.id == book_id
        assert book.isbn == isbn
        assert book.title == title
        assert book.language == language
        assert book.age_restriction == age_restriction
        assert book.purchase_price == price
        assert book.retail_price == price

