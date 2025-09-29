from datetime import datetime

from application.ports.id_generator import IdGenerator
from application.ports.time_provider import TimeProvider
from domain.entities.author.author import Author
from domain.entities.author.factory import AuthorFactory
from domain.entities.author.value_objects.author_name import AuthorName


class AuthorFactoryImpl(AuthorFactory):
    """Фабрика по созданию модели атвора"""
    def __init__(
            self,
            id_generator: IdGenerator,
            time_provider: TimeProvider
    ):
        self.__id_generator = id_generator
        self.__time_provider = time_provider

    def create_author(
            self,
            first_name: AuthorName,
            last_name: AuthorName,
            biography: str,
            author_photo_url: str,
            date_of_birth: datetime,
            country: str
    ) -> Author:
        author_id = self.__id_generator.generate_author_id()
        return Author(
                id=author_id,
                first_name=first_name,
                last_name=last_name,
                biography=biography,
                author_photo_url=author_photo_url,
                date_of_birth=date_of_birth,
                country=country,
                created_at=datetime.now(),
                updated_at=datetime.now()
        )
