import pytest
from domain.entities.author import AuthorName
from domain.entities.author import errors as text
from domain.entities.author.const import validate_pattern
from domain.common.domain_error import DomainError, DomainErrorType


class TestAuthorName:
    """Тесты для Value Object AuthorName"""

    def test_valid_author_name(self):
        name = AuthorName("Александр Сергеевич Пушкин")
        assert isinstance(name, AuthorName)

    def test_empty_author_name(self):
        with pytest.raises(DomainError) as excinfo:
            AuthorName("")
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message == text.EMPTY_AUTHOR_NAME

    def test_too_long_author_name(self):
        long_name = "a" * (validate_pattern.MAX_LENGTH + 1)
        with pytest.raises(DomainError) as excinfo:
            AuthorName(long_name)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message == text.TOO_LONG_AUTHOR_NAME

    def test_too_short_author_name(self):
        short_name = "ab"
        with pytest.raises(DomainError) as excinfo:
            AuthorName(short_name)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message == text.TOO_SHORT_AUTHOR_NAME

    def test_wrong_author_name_format(self):
        invalid_name = "$John Doe"
        with pytest.raises(DomainError) as excinfo:
            AuthorName(invalid_name)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message == text.WRONG_AUTHOR_NAME_FORMAT