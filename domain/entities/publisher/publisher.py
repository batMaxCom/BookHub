import dataclasses

from domain.entities.publisher.value_objects.email import Email
from domain.entities.publisher.value_objects.inn import INN
from domain.entities.publisher.value_objects.phone_number import PhoneNumber
from domain.entities.publisher.value_objects.publisher_id import PublisherId
from domain.entities.publisher.value_objects.publisher_name import PublisherName
from domain.entities.publisher.value_objects.url import URL



@dataclasses.dataclass
class Publisher:
    publisher_id: PublisherId #  ID издательства, Первичный ключ
    publisher_name: PublisherName #  Название издательства
    phone: PhoneNumber #  Телефон
    email: Email #  Электронная почта
    legal_address: str #  Юридический адрес
    website: URL #  Веб-сайт
    contact_person: str #  Контактное лицо
    tax_id: INN #  Идентификационный номер налогоплательщика, ИНН
    notes: str #  Примечания