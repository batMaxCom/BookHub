from domain.entities.publisher import Publishers
from domain.entities.publisher.value_objects import Email
from domain.entities.publisher.value_objects.inn import INN
from domain.entities.publisher.value_objects import PhoneNumber
from domain.entities.publisher.value_objects import PublisherId
from domain.entities.publisher.value_objects import PublisherName
from domain.entities.publisher.value_objects import URL

class TestPublishers:

    def test_create_valid_publishers(self):
        publishers = Publishers(
            publisher_id=PublisherId("pub-id"),
            publisher_name=PublisherName("Манн, Иванов и Фербер"),
            phone=PhoneNumber("+7 (495) 123-45-67"),
            email=Email("support@mann-ivanov-ferber.ru"),
            legal_address="Москва, ул. Тверская, д. 1",
            website=URL("https://mann-ivanov-ferber.ru"),
            contact_person="Иван Петров",
            tax_id=INN("1234567890"),
            notes="Издательство специализируется на деловой литературе."
        )

        assert isinstance(publishers, Publishers)
        assert publishers.publisher_id == PublisherId("pub-id")
        assert publishers.publisher_name == PublisherName("Манн, Иванов и Фербер")
        assert publishers.phone == PhoneNumber("+7 (495) 123-45-67")
        assert publishers.email == Email("support@mann-ivanov-ferber.ru")
        assert publishers.tax_id == INN("1234567890")