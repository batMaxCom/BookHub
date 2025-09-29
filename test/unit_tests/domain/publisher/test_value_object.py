import pytest

from domain.common.domain_error import DomainError, DomainErrorType
from domain.entities.publisher.value_objects import Email
from domain.entities.publisher import errors as text
from domain.entities.publisher.value_objects.inn import INN
from domain.entities.publisher.value_objects import PhoneNumber
from domain.entities.publisher.value_objects import PublisherName
from domain.entities.publisher.value_objects import URL


class TestEmail:
    @pytest.mark.parametrize("email_value", ["test@example.com", "admin@gmail.ru"])
    def test_valid_email(self, email_value):
        email = Email(value=email_value)
        assert isinstance(email, Email)

    @pytest.mark.parametrize("invalid_email_value", ["bad.email", "@example.com", "empty"])
    def test_invalid_email(self, invalid_email_value):
        with pytest.raises(DomainError) as excinfo:
            Email(value=invalid_email_value)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message in [text.EMPTY_EMAIL, text.TOO_LONG_EMAIL, text.WRONG_EMAIL_FORMAT]

class TestINN:
    @pytest.mark.parametrize("inn_value", ["1234567890", "123456789012"])  # Валидный юридический и физлицо
    def test_valid_inn(self, inn_value):
        inn = INN(value=inn_value)
        assert isinstance(inn, INN)

    @pytest.mark.parametrize("invalid_inn_value", ["123456789", "1234567890123", "abcde"])  # Не правильный формат
    def test_invalid_inn(self, invalid_inn_value):
        with pytest.raises(DomainError) as excinfo:
            INN(value=invalid_inn_value)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message in [text.EMPTY_INN, text.WRONG_INN_FORMAT, text.INVALID_INN_CHECKSUM]

class TestPhoneNumber:

    @pytest.mark.parametrize("phone_number_value", ["+7 (999) 123-45-67", "+1 (234) 567-8901"])
    def test_valid_phone_number(self, phone_number_value):
        phone = PhoneNumber(value=phone_number_value)
        assert isinstance(phone, PhoneNumber)

    @pytest.mark.parametrize("invalid_phone_number_value", ["abc", "(123)", "+7999"])
    def test_invalid_phone_number(self, invalid_phone_number_value):
        with pytest.raises(DomainError) as excinfo:
            PhoneNumber(value=invalid_phone_number_value)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message in [text.EMPTY_PHONE_NUMBER, text.WRONG_PHONE_NUMBER_FORMAT]

class TestPublisherName:

    @pytest.mark.parametrize("publisher_name_value", ["O’Reilly Media", "Альпина Паблишер"])
    def test_valid_publisher_name(self, publisher_name_value):
        pub_name = PublisherName(value=publisher_name_value)
        assert isinstance(pub_name, PublisherName)

    @pytest.mark.parametrize("invalid_publisher_name_value", ["", "a", "1234567890123456789012345678901234567890"])
    def test_invalid_publisher_name(self, invalid_publisher_name_value):
        with pytest.raises(DomainError) as excinfo:
            PublisherName(value=invalid_publisher_name_value)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message in [text.EMPTY_PUBLISHER_NAME, text.TOO_LONG_PUBLISHER_NAME,
                                         text.TOO_SHORT_PUBLISHER_NAME, text.WRONG_PUBLISHER_NAME_FORMAT]

class TestURL:
    @pytest.mark.parametrize("url_value", ["http://www.example.com", "https://google.com"])
    def test_valid_url(self, url_value):
        url = URL(value=url_value)
        assert isinstance(url, URL)

    @pytest.mark.parametrize("invalid_url_value", ["ftp://site", "not-a-url", "a" * 256])
    def test_invalid_url(self, invalid_url_value):
        with pytest.raises(DomainError) as excinfo:
            URL(value=invalid_url_value)
        assert excinfo.value.type == DomainErrorType.VALIDATION
        assert excinfo.value.message in [text.TOO_LONG_URL, text.WRONG_URL_FORMAT]