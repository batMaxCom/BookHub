from datetime import datetime

from application.common.application_error import ApplicationError, AppErrorType
from application.ports.time_provider import TimeProvider
from domain.entities.author import AuthorRepository

from application.common.const import errors as text
from domain.entities.author import AuthorId
from domain.entities.author import AuthorName


class UpdateAuthorUseCase:
    def __init__(
            self,
            repository: AuthorRepository,
            time_provider: TimeProvider
    ):
        self.__author_repository = repository
        self.__time_provider = time_provider

    def handle(
            self,
            author_id: AuthorId,
            first_name: AuthorName,
            last_name: AuthorName,
            biography: str,
            author_photo_url: str,
            date_of_birth: datetime,
            country: str
    ) -> AuthorId:
        author = self.__author_repository.find(
            author_id=author_id, hidden=False
        )
        if not author:
            raise ApplicationError(
                type=AppErrorType.NOT_FOUND,
                message=text.AUTHOR_NOT_FOUND
            )
        author_full_name = f"{first_name.value.lower()}_{last_name.value.lower()}" # ToDo: Изменить способ
        if (
                not author.ensure_can_different_name(author_full_name)
                and
                self.__author_repository.with_author_name(f"{first_name.value.lower()}_{last_name.value.lower()}")
        ):
            raise ApplicationError(
             type=AppErrorType.CONFLICT,
             message=text.AUTHOR_ALREADY_EXIST
            )
        author.edit(
            first_name=first_name,
            last_name=last_name,
            biography=biography,
            author_photo_url=author_photo_url,
            date_of_birth=date_of_birth,
            country=country,
            updated_at=self.__time_provider.current_time()
        )
        self.__author_repository.update(author)

        return author.id
