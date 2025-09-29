import pytest
from datetime import datetime, timedelta
from domain.entities.author import Author
from domain.entities.author import AuthorId
from domain.entities.author import AuthorName
from domain.common.domain_error import DomainError, DomainErrorType


class TestAuthor:
    """Тесты для агрегата Author"""

    def test_create_valid_author(self):
        author = Author(
            id=AuthorId('auth-1'),
            first_name=AuthorName("Алексей"),
            last_name=AuthorName("Толстой"),
            biography="Выдающийся русский писатель...",
            author_photo_url="https://example.com/photo.jpg",
            date_of_birth=datetime(1817, 11, 23),
            country="Россия"
        )
        assert isinstance(author, Author)
        assert author.first_name == AuthorName("Алексей")
        assert author.last_name == AuthorName("Толстой")
        assert author.biography == "Выдающийся русский писатель..."
        assert author.date_of_birth.year == 1817
        assert author.country == "Россия"

    def test_invalid_biography(self):
        with pytest.raises(TypeError):  # frozen class prevents attribute mutation
            author = Author(
                id=AuthorId('auth-1'),
                first_name=AuthorName("Алексей"),
                last_name=AuthorName("Толстой"),
                biography=None,  # недопустимое значение
                author_photo_url="https://example.com/photo.jpg",
                date_of_birth=datetime(1817, 11, 23),
                country="Россия"
            )
            assert author.biography is None

    def test_future_date_of_birth(self):
        future_date = datetime.now() + timedelta(days=365)
        with pytest.raises(DomainError) as excinfo:
            author = Author(
                id=AuthorId('auth-1'),
                first_name=AuthorName("Алексей"),
                last_name=AuthorName("Толстой"),
                biography="Выдающийся русский писатель...",
                author_photo_url="https://example.com/photo.jpg",
                date_of_birth=future_date,
                country="Россия"
            )
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message == "Автор не может родиться в будущем!"