from decimal import Decimal

import pytest

from domain.entities.book.value_objects.age_restriction import AgeRestriction
from domain.entities.book.value_objects.book_title import BookTitle
from domain.entities.book.value_objects.isbn import ISBN
from domain.entities.book.value_objects.language import Language
from domain.entities.book.value_objects.price import Price
from domain.common.domain_error import DomainError, DomainErrorType
from domain.entities.book.const import errors as text, validate_pattern


class TestAgeRestriction:
    @pytest.mark.parametrize("age_value", ["0+", "6+", "12+", "16+", "18+"])
    def test_valid_age_restriction(self, age_value):
        restriction = AgeRestriction(value=age_value)
        assert isinstance(restriction, AgeRestriction)

    @pytest.mark.parametrize("invalid_age_value", ["21+", "-1+", "", "A+"])
    def test_invalid_age_restriction(self, invalid_age_value):
        with pytest.raises(DomainError) as excinfo:
            AgeRestriction(value=invalid_age_value)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message == text.INVALID_AGE_RESTRICTION

class TestBookTitle:
    @pytest.mark.parametrize("title_value", ["Python Programming", "War and Peace"])
    def test_valid_book_title(self, title_value):
        book_title = BookTitle(value=title_value)
        assert isinstance(book_title, BookTitle)

    @pytest.mark.parametrize("invalid_title_value", ["", "a" * (validate_pattern.MAX_LENGTH + 1)])
    def test_empty_or_too_long_book_title(self, invalid_title_value):
        with pytest.raises(DomainError) as excinfo:
            BookTitle(value=invalid_title_value)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message in [text.EMPTY_BOOK_TITTLE, text.TOO_LONG_BOOK_TITTLE]

    @pytest.mark.parametrize("too_short_title", ["a" * (validate_pattern.MIN_LENGTH - 1)])
    def test_too_short_book_title(self, too_short_title):
        with pytest.raises(DomainError) as excinfo:
            BookTitle(value=too_short_title)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message == text.TOO_SHORT_BOOK_TITLE

    @pytest.mark.parametrize("wrong_format_title", ["123book"])
    def test_wrong_format_book_title(self, wrong_format_title):
        with pytest.raises(DomainError) as excinfo:
            BookTitle(value=wrong_format_title)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message == text.WRONG_BOOK_TITLE_FORMAT

class TestISBN:
    @pytest.mark.parametrize("isbn_value", ["978-3-16-148410-0", "0321127420"])
    def test_valid_isbn(self, isbn_value):
        isbn = ISBN(value=isbn_value)
        assert isinstance(isbn, ISBN)

    @pytest.mark.parametrize("invalid_isbn_value", ["abcde", "12345678901234", "123456789"])
    def test_invalid_isbn(self, invalid_isbn_value):
        with pytest.raises(DomainError) as excinfo:
            ISBN(value=invalid_isbn_value)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message == text.INVALID_ISBN

class TestLanguage:
    @pytest.mark.parametrize("language_code", ["ru", "en", "fr"])
    def test_valid_language(self, language_code):
        lang = Language(value=language_code)
        assert isinstance(lang, Language)

    @pytest.mark.parametrize("invalid_lang_code", ["rus", "eng", "a"])
    def test_invalid_language(self, invalid_lang_code):
        with pytest.raises(DomainError) as excinfo:
            Language(value=invalid_lang_code)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message == text.INVALID_LANGUAGE_CODE

class TestPrice:
    @pytest.mark.parametrize("price_value", [Decimal("10.5"), Decimal("100")])
    def test_positive_price(self, price_value):
        price = Price(value=price_value)
        assert isinstance(price, Price)

    @pytest.mark.parametrize("negative_price_value", [-10, Decimal("-5.5")])
    def test_negative_price(self, negative_price_value):
        with pytest.raises(DomainError) as excinfo:
            Price(value=negative_price_value)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message == text.NEGATIVE_PRICE